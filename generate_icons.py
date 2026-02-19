from PIL import Image, ImageDraw, ImageFont
import os

sizes = [72, 96, 128, 144, 152, 192, 384, 512]
os.makedirs('icons', exist_ok=True)

for size in sizes:
    img = Image.new('RGB', (size, size), '#0a1628')
    draw = ImageDraw.Draw(img)
    
    # Outer ring
    margin = size * 0.06
    draw.ellipse([margin, margin, size-margin, size-margin], 
                 outline='#c97c3a', width=max(2, size//40))
    
    # Inner circle fill
    inner = size * 0.15
    draw.ellipse([inner, inner, size-inner, size-inner], 
                 fill='#0f1f38')
    
    # Text "F" for FRAX
    fs = int(size * 0.45)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf', fs)
    except:
        font = ImageFont.load_default()
    
    bbox = draw.textbbox((0,0), 'F', font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    draw.text(((size-tw)//2 - bbox[0], (size-th)//2 - bbox[1] - size*0.02), 'F', 
              fill='#e8c170', font=font)
    
    img.save(f'icons/icon-{size}.png')
    print(f'Generated icon-{size}.png')

print('Done')
