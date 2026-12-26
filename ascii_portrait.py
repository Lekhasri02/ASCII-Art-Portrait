
from PIL import Image, ImageEnhance

photo = Image.open("myphoto.jpg").convert("RGB")

photo = ImageEnhance.Contrast(photo).enhance(1.3)
photo = ImageEnhance.Sharpness(photo).enhance(1.5)

chars = "@%#*+=-:. "

width = 180
height = int(photo.height / photo.width * width * 0.5)

photo = photo.resize((width, height))

result = []

for y in range(height):
    line = ""

    for x in range(width):
        r, g, b = photo.getpixel((x, y))

        brightness = (
            0.299 * r +
            0.587 * g +
            0.114 * b
        )

        index = int(brightness / 256 * len(chars))
        index = min(index, len(chars) - 1)

        line += chars[index]

    result.append(line)

with open("ascii_portrait.txt", "w") as file:
    file.write("\n".join(result))

print("\n".join(result))
print("\nASCII PORTRAIT CREATED!")
