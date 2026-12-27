"""Hamster vs Croissant: The Wordless Rescue — drawn with Pillow."""
from PIL import Image, ImageDraw

W, H = 1200, 900
img = Image.new("RGB", (W, H), (255, 248, 235))
d = ImageDraw.Draw(img)
d.rectangle([0, 700, W, H], fill=(240, 220, 190))
# the giant croissant, centre stage
for i, (x, y, r) in enumerate([(330, 470, 150), (480, 410, 190), (650, 400, 210), (820, 440, 180), (950, 510, 140)]):
    d.ellipse([x - r, y - r * 0.72, x + r, y + r * 0.72], fill=(222, 158, 74), outline=(180, 110, 40), width=6)
    d.arc([x - r * 0.6, y - r * 0.45, x + r * 0.6, y + r * 0.45], 200, 340, fill=(190, 120, 45), width=8)
# the hamster, pushing bravely from the left
d.ellipse([90, 500, 360, 760], fill=(245, 205, 160))
d.ellipse([120, 455, 205, 545], fill=(245, 205, 160))
d.ellipse([140, 475, 185, 525], fill=(240, 160, 160))
d.ellipse([285, 455, 370, 545], fill=(245, 205, 160))
d.ellipse([305, 475, 350, 525], fill=(240, 160, 160))
d.ellipse([160, 600, 330, 750], fill=(255, 240, 220))
d.ellipse([185, 575, 220, 615], fill=(35, 30, 30))
d.ellipse([280, 575, 315, 615], fill=(35, 30, 30))
d.ellipse([232, 625, 262, 650], fill=(235, 130, 150))
d.line([(330, 660), (430, 590)], fill=(245, 205, 160), width=36)
d.line([(330, 700), (440, 660)], fill=(245, 205, 160), width=36)
# no words, only effort lines
for y in (540, 600, 660):
    d.line([(40, y), (95, y)], fill=(200, 170, 130), width=7)
d.text((360, 830), "Hamster vs Croissant", fill=(90, 60, 35))
img.save("output.png")
print("saved output.png")
