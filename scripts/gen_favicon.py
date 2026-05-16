from PIL import Image, ImageDraw, ImageFont
import os

out_dir = os.path.join(os.path.dirname(__file__), '..', 'public')

def make_icon(size):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 255))
    draw = ImageDraw.Draw(img)

    # Draw border
    border_w = max(1, size // 40)
    draw.rectangle(
        [border_w, border_w, size - border_w - 1, size - border_w - 1],
        outline=(192, 192, 192, 255),
        width=border_w
    )

    # Draw text - use larger font size for small icons
    font_size = max(6, int(size * 0.3))
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
    except (OSError, IOError):
        font = ImageFont.load_default()

    text = "GTP"
    bbox = draw.textbbox((0, 0), text, font=font)
    tw = bbox[2] - bbox[0]
    th = bbox[3] - bbox[1]
    x = (size - tw) // 2
    y = (size - th) // 2 - bbox[1]
    draw.text((x, y), text, fill=(192, 192, 192, 255), font=font)
    return img

# Generate apple-touch-icon
icon_180 = make_icon(180)
icon_180.save(os.path.join(out_dir, 'favicon.png'), 'PNG')
print("Created favicon.png (180x180)")

# Generate ICO with 32px
icon_32 = make_icon(32)
icon_32.save(os.path.join(out_dir, 'favicon.ico'), format='ICO', sizes=[(32, 32)])
print("Created favicon.ico (32x32)")

print("Done!")
