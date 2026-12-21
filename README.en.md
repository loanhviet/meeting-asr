# Meeting Minutes ASR

A local workspace for Vietnamese meeting recordings. See **who said what and when**, replay turns flagged for review, and correct the transcript. With an LLM endpoint configured, generate minutes and ask questions with citations you can play back from the recording.

[Quick start](#quick-start) · [Documentation](#documentation) · [Tiếng Việt](README.md)

![Meeting Minutes ASR workspace with a transcript, minutes, and timestamped citations](web/design/workspace.png)

*Running application with sample data.*

## From recording to minutes

1. **Upload** a WAV, MP3, or M4A recording and follow transcription progress.
2. **Review** flagged turns. Replay and edit the text, rename or merge speakers, and keep the original recognition output alongside your edits.
3. **Verify the minutes** by opening sources for decisions and action items. Update assignees, due dates, and completion status. Regenerate the minutes from the edited transcript when needed.
4. **Export** Markdown or PDF to share, or SRT for subtitles.

## Quick start

Install Python 3.11 or 3.12, uv, Git, FFmpeg, and Node.js 24 on Linux. Set `HF_TOKEN` in `.env` with read access to the model checkpoints, including WeSpeaker. The first transcription downloads model weights. An NVIDIA GPU speeds up processing.

```bash
test -f .env || cp .env.example .env
# Set HF_TOKEN in .env before continuing.
uv sync --locked --extra api
uv run --no-sync python scripts/setup_dicow.py
uv run --no-sync meeting-asr doctor
(cd web && npm ci)
./scripts/dev.sh
```

Open `http://127.0.0.1:3000` and upload a recording. You can also [generate sample audio](docs/TESTING.md#audio-demo-tổng-hợp-không-cần-tự-thu-âm). The `doctor` command checks the DiCoW runtime. Checkpoint access is exercised during transcription. [Docker CPU and GPU setup](docs/DICOW.md#docker)

### Enable minutes and meeting questions

Transcription, review, and exports work with the default configuration. To add minutes and meeting questions, set `MEETING_LLM_ENABLED=true` and configure `MEETING_LLM_BASE_URL`, `MEETING_LLM_API_KEY`, and `MEETING_LLM_MODEL` in `.env`. The application sends the required transcript content to the configured LLM endpoint. [LLM configuration](docs/TESTING.md#3-tóm-tắt)

## Documentation

DiariZen provides speaker activity and DiCoW transcribes each target speaker. The stack uses Next.js, FastAPI, and SQLite. This version runs locally with a single worker and has no sign-in.

- [Architecture](docs/ARCHITECTURE.md) · [API](docs/architecture/api-reference.md) · [DiCoW runtime](docs/DICOW.md)
- [Setup and testing](docs/TESTING.md) · [Meeting questions](docs/ASKMEETING.md)
- [Report and design](docs/submission/README.md) · [DiCoW results](docs/experiments/RQ_DICOW_2026-11-23.md) · [Baseline comparison](docs/experiments/BASELINE_CASCADED_2026-11-30.md)

Developed by Lỗ Anh Việt and Phan Anh as part of CSE457.
