from pathlib import Path
from PIL import Image
import math
from time import *
import sys
from PIL.PngImagePlugin import PngInfo

def write(path, verbose=False):
    path = Path(path)
    if sys.platform == "win32":
        ltime = strftime(f"%m-%d_%H-%M-%S", localtime())
    elif sys.platform == "linux":
        ltime = strftime(f"%m-%d_%H:%M:%S", localtime())
    imgfile = "output_image-" + ltime + ".png"
    txt = open(path, "rb")
    text = txt.read()
    txt.close()
    leng = len(text)
    width = math.ceil(math.sqrt(leng/4))
    height = width
    image = Image.new("RGBA" ,(width, height))
    num = text
    n = 0
    img = image.load()
    for y in range(height):
        for x in range(width):
            r = num[n] if n < len(num) else 0
            g = num[n+1] if (n+1) < len(num) else 0
            b = num[n+2] if (n+2) < len(num) else 0
            a = num[n+3] if (n+3) < len(num) else 0
            n += 4
            if verbose:
                print(f"X:{x} Y:{y} - R:{r} G:{g} B:{b} A:{a}")
            img[x, y] = (r, g, b, a)
    metadata = PngInfo()
    metadata.add_text("filename", path.name)
    metadata.add_text("filesize", str(leng))
    image.save(imgfile, "PNG", pnginfo=metadata)