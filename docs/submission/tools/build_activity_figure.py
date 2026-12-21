"""Render the two halves of the usage-flow diagram and place them side by side (Hình 3.2).

A single activity diagram is one tall narrow column; two halves next to each other fill the
page width and halve the height. Output: figures/3-2-luong-su-dung.png
"""
from pathlib import Path

from PIL import Image

from build import PROJECT, ROOT, render

JAR = PROJECT / '.cache/submission-tools/plantuml.jar'
PARTS = [ROOT / 'diagrams/parts/02a-activity.puml', ROOT / 'diagrams/parts/02b-activity.puml']
OUT = ROOT / 'figures/3-2-luong-su-dung.png'

if __name__ == '__main__':
    images = []
    for part in PARTS:
        render(part, JAR)
        images.append(Image.open(part.with_suffix('.png')).convert('RGB'))
    gap = 60
    width = sum(i.width for i in images) + gap
    height = max(i.height for i in images)
    canvas = Image.new('RGB', (width, height), 'white')
    x = 0
    for image in images:
        canvas.paste(image, (x, 0))
        x += image.width + gap
    canvas.save(OUT, dpi=(160, 160))
    print('Wrote', OUT.relative_to(ROOT), canvas.size)
