"""Draws public/og/imb-scanner.png, the 1200x630 image link previews show
(Open Graph and X cards), from the app icon and two IMb screenshots: the page's reading card and
the details screen (tools/og-image/imb-details.png, Play screenshot 5).
Run from the site's folder: python3 tools/og-image/make.py (needs Pillow)."""
import os
from PIL import Image, ImageDraw, ImageFont

A = 'src/assets/imb-scanner'
W, H = 1200, 630
BAND, TEXT, MUTED, ACCENT, RULE = '#eef1f4', '#1c2430', '#4a5563', '#1b6b45', '#d5dbe1'

def font(bold, size):
    for f in (['/System/Library/Fonts/Supplemental/Arial Bold.ttf'] if bold else []) + ['/System/Library/Fonts/Supplemental/Arial.ttf', '/System/Library/Fonts/Helvetica.ttc']:
        if os.path.exists(f):
            return ImageFont.truetype(f, size)
    return ImageFont.load_default(size=size)

def phone(path, height):
    shot = Image.open(path).convert('RGB')
    shot = shot.resize((round(shot.width * height / shot.height), height), Image.Resampling.LANCZOS)
    mask = Image.new('L', shot.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, shot.width - 1, shot.height - 1], radius=22, fill=255)
    frame = Image.new('RGBA', (shot.width + 4, shot.height + 4), (0, 0, 0, 0))
    ImageDraw.Draw(frame).rounded_rectangle([0, 0, frame.width - 1, frame.height - 1], radius=24, fill=RULE)
    frame.paste(shot, (2, 2), mask)
    return frame

img = Image.new('RGB', (W, H), BAND)
d = ImageDraw.Draw(img)
icon = Image.open(f'{A}/icon.png').convert('RGBA').resize((112, 112), Image.Resampling.LANCZOS)
img.paste(icon, (72, 92), icon)
d.text((72, 236), 'IMb Scanner', font=font(True, 64), fill=TEXT)
y = 326
for line in ('Read what an Intelligent', 'Mail barcode says'):
    d.text((72, y), line, font=font(False, 38), fill=TEXT)
    y += 48
d.text((72, 452), 'Envelopes and USPS labels', font=font(False, 28), fill=MUTED)
d.text((72, 494), 'Free · offline · Android and iPhone', font=font(True, 28), fill=ACCENT)
d.text((72, 560), 'solvoj.net', font=font(False, 24), fill=MUTED)
# Two phones, the second lower, bleeding off the bottom edge.
# The text column ends near x = 580; the phones sit right of it.
p1 = phone(f'{A}/screen-2.png', 540)
p2 = phone('tools/og-image/imb-details.png', 540)  # an IMb reading's details (Play screenshot 5)
img.paste(p1, (612, 64), p1)
img.paste(p2, (W - p2.width - 36, 130), p2)
os.makedirs('public/og', exist_ok=True)
img.save('public/og/imb-scanner.png', optimize=True)
print('public/og/imb-scanner.png', img.size, os.path.getsize('public/og/imb-scanner.png'), 'bytes')
