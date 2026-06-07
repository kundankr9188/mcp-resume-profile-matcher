from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

path = Path(__file__).resolve().parents[1] / 'diagrams' / 'workflow.png'
img = Image.new('RGB', (900, 520), color=(255, 255, 255))
d = ImageDraw.Draw(img)
try:
    font = ImageFont.truetype('arial.ttf', 20)
except Exception:
    font = ImageFont.load_default()

boxes = [
    ('START', 50, 80, 250, 170),
    ('Receive Request', 320, 80, 520, 170),
    ('MCP Tool Call', 590, 80, 760, 170),
    ('Process Data', 320, 260, 520, 340),
    ('Return Result', 590, 260, 760, 340),
    ('END', 50, 260, 250, 340),
]
for label, x1, y1, x2, y2 in boxes:
    d.rectangle([x1, y1, x2, y2], outline='black', width=3, fill='#f0f8ff')
    bbox = d.textbbox((0, 0), label, font=font)
    w, h = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text((x1 + (x2 - x1 - w) / 2, y1 + (y2 - y1 - h) / 2), label, fill='black', font=font)

arrows = [
    ((250, 125), (320, 125)),
    ((520, 125), (590, 125)),
    ((650, 170), (650, 260)),
    ((520, 300), (590, 300)),
    ((250, 300), (50, 300)),
]
for (x1, y1), (x2, y2) in arrows:
    d.line([x1, y1, x2, y2], fill='black', width=3)
    if x1 == x2:
        if y2 > y1:
            d.polygon([(x2 - 7, y2 - 12), (x2 + 7, y2 - 12), (x2, y2)], fill='black')
        else:
            d.polygon([(x2 - 7, y2 + 12), (x2 + 7, y2 + 12), (x2, y2)], fill='black')
    else:
        if x2 > x1:
            d.polygon([(x2 - 12, y2 - 7), (x2 - 12, y2 + 7), (x2, y2)], fill='black')
        else:
            d.polygon([(x2 + 12, y2 - 7), (x2 + 12, y2 + 7), (x2, y2)], fill='black')

img.save(path)
print('Generated', path)
