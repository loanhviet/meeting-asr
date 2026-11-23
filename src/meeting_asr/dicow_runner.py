"""Run pinned author code in its own environment, without the baseline imports."""

import argparse
import gc
import importlib.metadata
import json
import random
import subprocess
import sys
import time
from pathlib import Path


def runtime_information():
    """Inspect the actual inference interpreter without downloading model weights."""
    import torch
    from huggingface_hub import get_token

    gpu = None
    if torch.cuda.is_available():
        props = torch.cuda.get_device_properties(0)
        gpu = {"name": props.name, "memory_gib": round(props.total_memory / 1024**3, 2)}
    return {
        "python": sys.version.split()[0],
        "packages": {
            name: importlib.metadata.version(name)
            for name in ("torch", "torchaudio", "transformers", "pyannote.audio", "speechbrain")
        },
        "gpu": gpu,
        "hf_token_present": bool(get_token()),
    }


def segment_logprobs(segments, first_special):
    """Per generated segment: mean and min log-probability of its text tokens.

    Each long-form segment keeps the window output it was sliced from ("result"), whose
    "scores" align one-to-one with that window's generated "sequences".
    """
    import torch

    offsets, out = {}, []
    for segment in segments:
        result = segment.get("result")
        tokens = segment["tokens"].tolist()
        entry = {
            "start": float(segment["start"]),
            "end": float(segment["end"]),
            "avg_logprob": None,
            "min_logprob": None,
        }
        if isinstance(result, dict) and result.get("scores"):
            sequence = result["sequences"].tolist()
            position = offsets.get(id(result), 0)
            if sequence[position : position + len(tokens)] == tokens:
                offsets[id(result)] = position + len(tokens)
                values = [
                    torch.log_softmax(result["scores"][position + i].float(), -1)[token].item()
                    for i, token in enumerate(tokens)
                    if token < first_special
                ]
                values = [v for v in values if v > float("-inf")]
                if values:
                    entry["avg_logprob"] = sum(values) / len(values)
                    entry["min_logprob"] = min(values)
        out.append(entry)
    return out


def event(stage, progress):
    print("MEETING_DICOW_EVENT " + json.dumps({"stage": stage, "progress": progress}), flush=True)


def run(request):
    import numpy as np
    import torch
    from huggingface_hub import hf_hub_download, snapshot_download
    from pyannote.core import Annotation, Segment

    upstream = Path(request["upstream_dir"])
    sys.path.insert(0, str(upstream / "DiariZen"))
    sys.path.insert(0, str(upstream))
    from diarizen.pipelines.inference import DiariZenPipeline
    from inference import create_lower_uppercase_mapping
    from pipeline import DiCoWPipeline
    from transformers import AutoFeatureExtractor, AutoModelForSpeechSeq2Seq, AutoTokenizer

    random.seed(request["seed"])
    np.random.seed(request["seed"])
    torch.manual_seed(request["seed"])
    device = request["device"]
    if device == "auto":
        device = "cuda" if torch.cuda.is_available() else "cpu"
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable in the author runtime")
    started = time.perf_counter()
    if device == "cuda":
        torch.cuda.reset_peak_memory_stats()
    event("M2", 0.2)
    diarization_peak = 0
    if request["oracle_rttm"]:
        annotation = Annotation()
        for index, line in enumerate(Path(request["oracle_rttm"]).read_text().splitlines()):
            if not line.strip():
                continue
            fields = line.split()
            if len(fields) != 10 or fields[0] != "SPEAKER":
                raise ValueError("Invalid oracle RTTM")
            start, length = float(fields[3]), float(fields[4])
            annotation[Segment(start, start + length), index] = fields[7]
        backend = "oracle"
    else:
        if request["diarization_backend"] != "diarizen":
            raise ValueError("Author profile requires diarizen, or pass an oracle RTTM")
        model_dir = snapshot_download(
            request["diarization_model"], revision=request["diarization_revision"]
        )
        embedding = hf_hub_download(
            "pyannote/wespeaker-voxceleb-resnet34-LM",
            "pytorch_model.bin",
            revision=request["embedding_revision"],
        )
        from pyannote.audio.core.task import Problem, Resolution, Specifications

        with torch.serialization.safe_globals(
            [torch.torch_version.TorchVersion, Specifications, Problem, Resolution]
        ):
            diarizer = DiariZenPipeline(Path(model_dir), embedding).to(torch.device(device))
        diarizer.embedding_batch_size = request["diarization_batch_size"]
        diarizer.segmentation_batch_size = request["diarization_batch_size"]
        if request["max_speakers"] is not None:
            diarizer.max_speakers = request["max_speakers"]
        annotation = diarizer(request["audio"])
        if device == "cuda":
            diarization_peak = torch.cuda.max_memory_allocated()
        del diarizer
        gc.collect()
        if device == "cuda":
            torch.cuda.empty_cache()
        backend = "diarizen"
    labels = annotation.labels()
    mapping = {label: f"SPEAKER_{index:02d}" for index, label in enumerate(labels)}
    annotation = annotation.rename_labels(mapping=mapping)
    speakers = annotation.labels()
    segments = [
        {"start": span.start, "end": span.end, "speaker": speaker}
        for span, _, speaker in annotation.itertracks(yield_label=True)
    ]
    diarization_elapsed = time.perf_counter() - started
    event("M3", 0.4)
    asr_started = time.perf_counter()
    if device == "cuda":
        torch.cuda.reset_peak_memory_stats()
    dtype = torch.float16 if device == "cuda" else torch.float32
    model = AutoModelForSpeechSeq2Seq.from_pretrained(
        request["model_name"],
        revision=request["model_revision"],
        trust_remote_code=True,
        torch_dtype=dtype,
        low_cpu_mem_usage=True,
    ).eval()
    if getattr(model.config, "mt_num_speakers", 1) != 1:
        raise ValueError("Sequential target decoding requires a single-target checkpoint")
    if getattr(model.config, "use_enrollments", False):
        raise ValueError("This adapter supports DiCoW FDDT checkpoints, not SE-DiCoW")
    tokenizer = AutoTokenizer.from_pretrained(
        request["model_name"], revision=request["model_revision"]
    )
    features = AutoFeatureExtractor.from_pretrained(
        request["model_name"], revision=request["model_revision"]
    )
    create_lower_uppercase_mapping(tokenizer)
    model.set_tokenizer(tokenizer)

    class FixedDiarizer:
        def __call__(self, unused_path):
            return annotation

    pipeline = DiCoWPipeline(
        model,
        diarization_pipeline=FixedDiarizer(),
        tokenizer=tokenizer,
        feature_extractor=features,
        device=torch.device(device),
    )
    timestamped = []
    raw_outputs = []
    segment_scores = []
    logprob_fallbacks = []
    # Capture long-form segments (with window scores) before the author code flattens them.
    # ponytail: audio <= 30 s takes the short-form path and gets no logprobs; beams > 1 skip too.
    captured = []
    flatten = model._fix_timestamps_from_segmentation

    def capture(output):
        captured.append(output["segments"][0])
        return flatten(output)

    model._fix_timestamps_from_segmentation = capture
    first_special = tokenizer.eos_token_id
    score_kwargs = (
        {"logprob_threshold": -1e9, "temperature": 0.0} if request["num_beams"] == 1 else {}
    )
    if speakers:
        samples = next(pipeline.preprocess(request["audio"]))

        def decode(index, extra):
            # _forward pops keys from its input, so every attempt needs a fresh target dict.
            target = {
                key: value[index : index + 1].to(device=device, dtype=dtype)
                if torch.is_tensor(value) and key in {"input_features", "stno_mask"}
                else value[index : index + 1].to(device)
                if torch.is_tensor(value) and key == "attention_mask"
                else value
                for key, value in samples.items()
            }
            with torch.inference_mode():
                return pipeline._forward(
                    target,
                    return_timestamps=True,
                    language=request["language"],
                    task="transcribe",
                    num_beams=request["num_beams"],
                    ctc_weight=request["ctc_weight"],
                    # Blocks decoding loops such as one syllable repeated for a whole window.
                    **(
                        {"no_repeat_ngram_size": request["no_repeat_ngram_size"]}
                        if request.get("no_repeat_ngram_size")
                        else {}
                    ),
                    **extra,
                )

        for index, speaker in enumerate(speakers):
            try:
                decoded = decode(index, score_kwargs)
            except IndexError:
                # transformers 4.42 indexes an empty sequence when a non-final window decodes to
                # EOS only with scores requested; decode this target again without logprobs.
                captured.clear()
                decoded = decode(index, {})
                logprob_fallbacks.append(speaker)
            text = tokenizer.batch_decode(
                decoded["tokens"], decode_with_timestamps=True, skip_special_tokens=True
            )[0]
            raw_outputs.append(text)
            timestamped.append(pipeline.postprocess_text(text))
            segment_scores.append(
                segment_logprobs(captured.pop(), first_special) if captured else []
            )
            captured.clear()
            del decoded
    revisions = {
        "author_commit": request["author_commit"],
        "diarizen_code_commit": subprocess.check_output(
            ["git", "-C", str(upstream / "DiariZen"), "rev-parse", "HEAD"], text=True
        ).strip(),
        "model_name": request["model_name"],
        "model_revision": request["model_revision"],
        "diarization_model": request["diarization_model"],
        "diarization_revision": request["diarization_revision"],
        "embedding_revision": request["embedding_revision"],
        "language": request["language"],
        "device": device,
        "gpu": torch.cuda.get_device_name(0) if device == "cuda" else None,
        "dtype": str(dtype),
        "num_beams": request["num_beams"],
        "ctc_weight": request["ctc_weight"],
        "no_repeat_ngram_size": request.get("no_repeat_ngram_size", 0),
        "logprob_fallback_speakers": logprob_fallbacks,
        "target_batch_size": 1,
        "diarization_elapsed_sec": diarization_elapsed,
        "asr_elapsed_sec": time.perf_counter() - asr_started,
        "diarization_peak_cuda_allocated_bytes": diarization_peak,
        "asr_peak_cuda_allocated_bytes": torch.cuda.max_memory_allocated()
        if device == "cuda"
        else 0,
        "packages": {
            name: importlib.metadata.version(name)
            for name in ["torch", "torchaudio", "transformers", "pyannote.audio"]
        },
    }
    Path(request["output"]).write_text(
        json.dumps(
            {
                "backend": backend,
                "speakers": speakers,
                "segments": segments,
                "timestamped_outputs": timestamped,
                "raw_outputs": raw_outputs,
                "segment_scores": segment_scores,
                "provenance": revisions,
            },
            ensure_ascii=False,
            indent=2,
        )
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--request", type=Path)
    mode.add_argument("--inspect", action="store_true")
    args = parser.parse_args()
    if args.inspect:
        print(json.dumps(runtime_information()))
    else:
        run(json.loads(args.request.read_text()))
