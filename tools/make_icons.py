"""從 images/su.jpeg 裁出臉，產生 favicon.ico（16/32/48）與 apple-touch-icon.png（180）。
小尺寸先把線條加粗，不然縮小後看不見。用法：python3 tools/make_icons.py"""
from PIL import Image, ImageFilter

PEACH = (254, 166, 120)
src = Image.open('images/su.jpeg').convert('RGB')
CROPS = {
    'wide': (165, 185, 655, 675),   # 整顆頭，給 180px
    'face': (200, 215, 620, 635),   # 臉，給 32/48px
    'tight': (265, 270, 575, 580),  # 瀏海＋圓眼鏡，給 16px
}

def icon(size, thicken, crop='face'):
    im = src.crop(CROPS[crop])
    if thicken:
        im = im.filter(ImageFilter.MinFilter(thicken))   # 深色線條往外長 = 加粗
    return im.resize((size, size), Image.LANCZOS)

icon(180, 3, 'wide').save('apple-touch-icon.png', optimize=True)
big = icon(48, 9)
big.save('favicon.ico', sizes=[(16, 16), (32, 32), (48, 48)],
         append_images=[icon(32, 11), icon(16, 13, 'tight')])
# 預覽用
prev = Image.new('RGB', (180 + 48 + 32 + 16 + 80, 180), 'white')
x = 0
for im in [icon(180, 3, 'wide'), icon(48, 9), icon(32, 11), icon(16, 13, 'tight')]:
    prev.paste(im, (x, 0)); x += im.width + 20
prev.save(__import__('sys').argv[1] if len(__import__('sys').argv) > 1 else '/dev/null', 'PNG')
