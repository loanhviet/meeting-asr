"""Inspect local contracts without model downloads, network calls or real job writes."""
import ast
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import tempfile
import yaml
from meeting_asr.api import create_app
from meeting_asr.jobs import JobStore

ROOT = Path(__file__).resolve().parents[1]
PROJECT = ROOT.parents[1]
manifest = json.loads((ROOT/'diagrams/manifest.json').read_text())
config = yaml.safe_load((PROJECT/'configs/default.yaml').read_text())
with tempfile.TemporaryDirectory(prefix='architecture-contracts-') as folder:
    app = create_app(config=config, root=folder, start_worker=False)
    store = app.state.store
    with store.connect() as db:
        tables = {}
        for name, sql in db.execute("SELECT name,sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall():
            tables[name] = {'sql': sql, 'columns': [dict(row) for row in db.execute(f'PRAGMA table_info({name})')], 'foreign_keys': [dict(row) for row in db.execute(f'PRAGMA foreign_key_list({name})')], 'indexes': []}
            for index in db.execute(f'PRAGMA index_list({name})').fetchall():
                tables[name]['indexes'].append({'unique':bool(index['unique']), 'columns':[row['name'] for row in db.execute(f'PRAGMA index_info({index["name"]})')]})
        journal = db.execute('PRAGMA journal_mode').fetchone()[0]
    routes = [{'path':r.path,'methods':sorted(r.methods),'operation':r.name} for r in app.routes if r.path.startswith('/api/')]
    openapi = app.openapi()
    assert not openapi.get('components',{}).get('securitySchemes')
    assert all(not op.get('security') for path in openapi['paths'].values() for op in path.values())
    (ROOT/'validation/api-openapi.json').write_text(json.dumps(openapi, ensure_ascii=False,indent=2)+'\n')

# Compare every ERD table, column, declared type and primary key to actual SQLite.
erd=(ROOT/'diagrams/mermaid/10-entity-relationship-diagram.mmd').read_text()
import re
blocks=re.findall(r'^ (\w+) \{\n(.*?)^ \}',erd,re.M|re.S)
assert {name for name,_ in blocks} == set(tables)
for name,body in blocks:
    cols=[]
    for line in body.splitlines():
        bits=line.split()
        if bits:cols.append((bits[1],bits[0], 'PK' in bits[2:]))
    actual=[(r['name'],r['type'],bool(r['pk'])) for r in tables[name]['columns']]
    assert cols==actual,(name,cols,actual)
assert len(tables)==6 and journal=='wal'
assert not any(table['foreign_keys'] for table in tables.values())
assert any(x['unique'] and x['columns']==['job_id','request_key'] for x in tables['ask_answers']['indexes'])

# Resolve all referenced code files, record their current content, and parse Python.
refs=sorted({r for item in manifest for r in item['refs']})
source_refs={}
for reference in refs:
    p=PROJECT/reference
    assert p.is_file(),reference
    data=p.read_bytes()
    if p.suffix=='.py':ast.parse(data.decode())
    source_refs[reference]={'sha256':hashlib.sha256(data).hexdigest(), 'lines':len(data.splitlines())}

report={'generated_at':datetime.now(timezone.utc).isoformat(),'tables':tables,'journal_mode':journal,'api_routes':routes,'api_authentication':'No security schemes or operation security requirements in current app','erd_matches_runtime_schema':True,'foreign_key_constraints':0,'source_references':source_refs,'default_engine':config['asr']['engine'],'default_diarization':config['diarization']['backend'],'default_llm_enabled_in_yaml':config['llm']['enabled'],'checks_scope':'Temporary database + in-process API contract; no live server, inference, deployment or provider calls'}
(ROOT/'validation/implementation-checks.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
intro='''# Database Schema Reference

Cơ sở dữ liệu được tạo thử trong thư mục tạm bằng `JobStore`, rồi đọc bằng PRAGMA và sqlite_master. Không đọc hoặc sửa DB cuộc họp hiện có. ERD đã được so từng tên bảng, cột, declared type và khóa chính với kết quả này.

Nguồn: [jobs.py](../../src/meeting_asr/jobs.py) · [ERD](views/10-entity-relationship-diagram.md) · [Kết quả kiểm tra](validation/implementation-checks.json).

Có sáu bảng nghiệp vụ; SQLite có thêm sqlite_sequence phục vụ AUTOINCREMENT. Dùng WAL, không khai báo FOREIGN KEY. Các quan hệ job_id được kiểm soát bởi logic ứng dụng, không có ON DELETE CASCADE. `summary_template` được bổ sung lúc startup nếu chưa tồn tại; đây không phải hệ migration có version.

'''
parts=[intro]
for name,table in tables.items():
    parts.append(f'## {name}\n\n| Cột | Kiểu SQLite | NOT NULL | Vị trí trong PK | Mặc định |\n|---|---|---|---|---|')
    for c in table['columns']:
        parts.append(f"| `{c['name']}` | {c['type']} | {bool(c['notnull'])} | {c['pk']} | `{c['dflt_value']}` |")
    parts.append('\n```sql\n'+table['sql']+';\n```\n')
parts.append('''## Filesystem Persistence

```text
results/jobs/
  jobs.sqlite3
  worker.lock
  <job_id>/
    audio.wav | audio.mp3 | audio.m4a
    artifacts/
      minutes.json
      transcript.json
      diarization.rttm
      diarsignals.json
      run.json
      summary_status.json
      dicow-provenance.json       # DiCoW only
      dicow-author-output.json    # DiCoW only
      dicow-runtime.log           # subprocess run; cache miss
```

`minutes.json` là đầu ra gốc của pipeline. GET result hợp nhất bản gốc với edits, assignments, speaker names và jobs.summary_json; không chuẩn hóa transcript thành bảng. Job summary-only cập nhật summary_json/summary_revision trong SQL. File gốc không bị sửa bởi thao tác review; chạy lại pipeline có thể ghi lại artifact của lần chạy đó.

`turn_id` tham chiếu lượt trong JSON, không phải FK tới bảng turns. `speakers` chỉ chứa tên do người dùng đặt, nên assignments không phụ thuộc vào việc một dòng speakers đã tồn tại. `ask_answers` có UNIQUE(job_id, request_key); GET trả tối đa 20 dòng gần nhất nhưng không xóa các dòng cũ. Job list trả tối đa 50 job, history trả tối đa 100 sự kiện.
''')
(ROOT/'database-schema.md').write_text('\n'.join(parts))
print(f'PASS: {len(tables)} tables, ERD exact columns/PK, no SQL FKs, WAL, {len(routes)} API routes and {len(refs)} source references')
