"""Check finalized documentation links, naming, exports and render provenance."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import struct
import sys
from urllib.parse import unquote
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
PROJECT=ROOT.parents[1]
manifest=json.loads((ROOT/'diagrams/manifest.json').read_text())
render=json.loads((ROOT/'render-validation.json').read_text())
rendered={x['stem']:x for x in render['diagrams']}
errors=[]
checks=[]
def check(condition,message):
    checks.append({'check':message,'passed':bool(condition)})
    if not condition:errors.append(message)
check([x['number'] for x in manifest]==list(range(1,18)), 'Numbering is contiguous 01-17')
all_sources={p.relative_to(ROOT).as_posix() for folder in ['mermaid','plantuml'] for p in (ROOT/f'diagrams/{folder}').glob('*') if p.suffix in {'.mmd','.puml'}}
check(all_sources=={x['source'] for x in manifest}, 'Only canonical sources remain in active diagram directories')
assets=[]
for item in manifest:
    stem=item['stem']
    check(bool(re.fullmatch(r'\d{2}-[a-z0-9]+(?:-[a-z0-9]+)*',stem)),f'{stem}: kebab-case name')
    title=f"{item['number']:02d} - {item['title']}"
    source=ROOT/item['source']
    check(source.is_file(),f'{stem}: source exists')
    if not source.is_file():continue
    text=source.read_text()
    check(title in text,f'{stem}: source title matches catalog')
    check(text.isascii(),f'{stem}: diagram labels use ASCII English text')
    check(Path(item['source']).stem==stem,f'{stem}: source basename')
    check((ROOT/item['page']).is_file(),f'{stem}: Vietnamese explanation exists')
    check(all((PROJECT/r).is_file() for r in item['refs']),f'{stem}: referenced implementation files exist')
    record=rendered.get(stem,{})
    check(record.get('source_sha256')==hashlib.sha256(source.read_bytes()).hexdigest(),f'{stem}: render source hash is current')
    check(record.get('config_sha256')==hashlib.sha256((ROOT/'tools/mermaid-config.json').read_bytes()).hexdigest(),f'{stem}: render configuration hash is current')
    row={'stem':stem}
    for fmt in ['svg','png']:
        path=ROOT/item[fmt]
        check(path.is_file() and path.stem==stem,f'{stem}: {fmt} exists with matching basename')
        if not path.is_file():continue
        provenance=record.get('formats',{}).get(fmt,{})
        check(provenance.get('success') and provenance.get('returncode')==0,f'{stem}: {fmt} renderer succeeded')
        check(provenance.get('sha256')==hashlib.sha256(path.read_bytes()).hexdigest(),f'{stem}: {fmt} output hash matches render')
        if fmt=='svg':
            try:
                xml=ET.parse(path).getroot();check(xml.tag.endswith('svg'),f'{stem}: valid SVG XML')
                raw=path.read_text();labels=' '.join(''.join(xml.itertext()).split())
                check(title in labels,f'{stem}: rendered SVG contains title')
                check('foreignObject' not in raw,f'{stem}: SVG does not depend on HTML foreignObject')
                check('Syntax Error?' not in labels and 'Syntax error in text' not in labels,f'{stem}: no renderer error placeholder')
                row['svg_viewBox']=xml.attrib.get('viewBox')
            except ET.ParseError:
                check(False,f'{stem}: SVG XML parse failed')
        else:
            raw=path.read_bytes()
            check(raw[:8]==b'\x89PNG\r\n\x1a\n',f'{stem}: PNG signature')
            width,height=struct.unpack('>II',raw[16:24]);row['png_dimensions']=[width,height]
            check(width>=1000 and height>=600,f'{stem}: PNG report dimensions')
    assets.append(row)

# Resolve file and anchor links, ignoring fenced code and external URLs.
files=list(ROOT.rglob('*.md'))+[PROJECT/'ARCHITECTURE.md',PROJECT/'document/diagrams/README.md',PROJECT/'document/diagrams/PROJECT_FLOWS.md']
link_count=0
for file in files:
    if 'archive' in file.relative_to(PROJECT).parts:continue
    raw=re.sub(r'```.*?```','',file.read_text(),flags=re.S)
    for target in re.findall(r'!?\[[^\]\n]*\]\(([^\n]+?)\)',raw):
        target=target.strip().split(' "',1)[0].strip('<>')
        if re.match(r'^[a-zA-Z][\w+.-]*:',target):continue
        location,_,anchor=unquote(target).partition('#')
        if not location and not anchor:continue
        resolved=(file.parent/location).resolve() if location else file.resolve()
        link_count+=1
        if not resolved.exists():errors.append(f'Broken link: {file.relative_to(PROJECT)} -> {target}')
        elif anchor and resolved.suffix=='.md':
            headings=re.findall(r'^#{1,6}\s+(.+)$',resolved.read_text(),re.M)
            slugs=[]
            for heading in headings:
                slug=re.sub(r'[^\w\- ]','',heading.lower()).replace(' ','-')
                slugs.append(slug)
            if anchor not in slugs:errors.append(f'Broken anchor: {file.relative_to(PROJECT)} -> {target}')
check(not any(x.startswith('Broken') for x in errors),f'Internal file/anchor links resolved ({link_count} references)')

# Preserve all existing application/configuration content from before the audit.
before=PROJECT/'.cache/architecture-tools/protected-files-before.json'
if before.exists():
    protected=json.loads(before.read_text());changed=[p for p,h in protected.items() if not (PROJECT/p).is_file() or hashlib.sha256((PROJECT/p).read_bytes()).hexdigest()!=h]
    check(not changed,f'Application/configuration files unchanged ({len(protected)} hashes)')
else:
    changed=None
report={'generated_at':datetime.now(timezone.utc).isoformat(),'passed':not errors,'checks':checks,'errors':errors,'internal_links_checked':link_count,'assets':assets,'protected_files_changed':changed,'scope':'Active architecture package plus repository architecture entry point and historical diagram notices'}
(ROOT/'validation/package-validation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('PASS' if not errors else 'FAIL',len(checks),'checks;',link_count,'internal links;',len(manifest),'diagrams')
for error in errors:print(error)
sys.exit(bool(errors))
