'''
python3 pixelify.py
python3 pixelify.py ./pictures/image.smth
python3 pixelify.py ./pictures/image.smth scale(int)
Change following variables:
    color - if you want your image to be colorful or not
    use_palette - wether to use a certain palette or not (if color == True)
    palette - to choose specific color palette to use
'''

from PIL import Image
import sys
import math

def find_distance(p1, p2):
    x1, y1, z1 = p1[0], p1[1], p1[2]
    x2, y2, z2 = p2[0], p2[1], p2[2]
    dist = math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2) + math.pow(z2 - z1, 2))
    return dist

size_x = 100

simple_palette = [(0, 0, 0), (255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 255)]
wplace_palette = [(0, 0, 0), (60, 60, 60), (120, 120, 120), (210, 210, 210), (255, 255, 255), (96, 0, 24), (237, 28, 36), (255, 127, 39), (246, 170, 9), (249, 221, 59), (255, 250, 188), (14, 185, 104), (19, 230, 123), (135, 255, 94), (12, 129, 110), (16, 174, 166), (19, 225, 190), (40, 80, 158), (64, 147, 228), (96, 247, 242), (107, 80, 246), (153, 177, 251), (120, 12, 153), (170, 56, 185), (224, 159, 249), (203, 0, 122), (236, 31, 128), (243, 141, 169), (104, 70, 52), (149, 104, 42), (248, 178, 119)]

if len(sys.argv) > 2:
    im = Image.open(sys.argv[1], 'r').convert('RGB')
    scale = int(sys.argv[2]) # pix per symbol
elif len(sys.argv) > 1:
    im = Image.open(sys.argv[1], 'r').convert('RGB')
    scale = 10
else:
    im = Image.open('pictures/spamton.png', 'r').convert('RGB')
    scale = 2
    print("NOW'S YOUR CHANCE TO BE A [[BIG SHOT]]!!")

pix_val = list(im.getdata())
space = " "
color = True
use_palette = True
palette = wplace_palette

for i in range(0, im.size[1], scale):
    line = ""
    for j in range(0, im.size[0], scale):
        pix = pix_val[i * im.size[0] + j]
        
        if color:
            if use_palette:
                closest_color = (0, 0, 0)
                closest_dist = 441.68
                for color in palette:
                    dist = find_distance(color, pix)
                    if (dist < closest_dist):
                        closest_dist = dist
                        closest_color = color
                pix = closest_color
            line += f"\x1b[38;2;{pix[0]};{pix[1]};{pix[2]}m■{space}\x1b[0m"
        else:
            luminance = 0.2126 * pix[0] + 0.7152 * pix[1] + 0.0722 * pix[2]
            if (luminance < 52):
                line += "." + space
                continue
            elif (luminance < 103):
                line += "‥" + space
                continue
            elif (luminance < 154):
                line += "⁖" + space
                continue
            elif (luminance < 205):
                line += "⁘" + space
                continue
            elif (luminance < 256):
                line += "⁙" + space
                continue
    print(line)
