"""Render the diagram manifest; application dependencies are not changed."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
TOOL_CACHE = PROJECT / '.cache/architecture-tools'
MMDC = Path(os.environ.get('MMDC', TOOL_CACHE / 'node_modules/.bin/mmdc'))
JAR = Path(os.environ.get('PLANTUML_JAR', TOOL_CACHE / 'plantuml-1.2025.2.jar'))
MANIFEST = json.loads((ROOT / 'diagrams/manifest.json').read_text())

def render(item):
    source = ROOT / item['source']
    result = {'stem': item['stem'], 'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(), 'config_sha256': hashlib.sha256((ROOT/'tools/mermaid-config.json').read_bytes()).hexdigest(), 'formats': {}}
    for fmt in ('svg', 'png'):
        output = ROOT / item[fmt]
        output.parent.mkdir(exist_ok=True, parents=True)
        if source.suffix == '.mmd':
            command = [str(MMDC), '-i', str(source), '-o', str(output), '-c', str(ROOT/'tools/mermaid-config.json'), '-p', str(ROOT/'tools/puppeteer-config.json'), '-b', 'white', '-w', '2400', '-s', '2', '-q']
            completed = subprocess.run(command, capture_output=True, timeout=120)
        else:
            command = ['java', '-Djava.awt.headless=true', '-DPLANTUML_LIMIT_SIZE=12000', '-jar', str(JAR), '-charset', 'UTF-8', '-failfast2', '-pipe', f'-t{fmt}']
            completed = subprocess.run(command, input=source.read_bytes(), capture_output=True, timeout=120)
            if completed.returncode == 0:
                output.write_bytes(completed.stdout)
        success = completed.returncode == 0 and output.is_file() and output.stat().st_size > 100
        result['formats'][fmt] = {'success': success, 'returncode': completed.returncode, 'stderr': completed.stderr.decode(errors='replace')[-4000:], 'bytes': output.stat().st_size if output.exists() else 0}
        if success:
            result['formats'][fmt]['sha256'] = hashlib.sha256(output.read_bytes()).hexdigest()
    print(item['stem'], 'PASS' if all(x['success'] for x in result['formats'].values()) else 'FAIL', flush=True)
    return result

if __name__ == '__main__':
    selected = [item for item in MANIFEST if len(sys.argv) == 1 or item['stem'] in sys.argv[1:]]
    results = list(ThreadPoolExecutor(max_workers=2).map(render, selected))
    report_path = ROOT/'render-validation.json'
    if len(selected) != len(MANIFEST) and report_path.exists():
        previous = {item['stem']: item for item in json.loads(report_path.read_text())['diagrams']}
        previous.update({item['stem']: item for item in results})
        results = [previous[item['stem']] for item in MANIFEST if item['stem'] in previous]
    report = {'generated_at': datetime.now(timezone.utc).isoformat(), 'mermaid_cli': '11.12.0', 'mermaid_engine': '11.17.2', 'plantuml': '1.2025.2', 'plantuml_jar_sha256': hashlib.sha256(JAR.read_bytes()).hexdigest(), 'diagrams': results}
    report_path.write_text(json.dumps(report, indent=2)+'\n')
    raise SystemExit(0 if all(fmt['success'] for item in results for fmt in item['formats'].values()) else 1)
