from PIL import Image
from pathlib import Path
from time import *
import sys
def read(path, verbose=False):
    path = Path(path)
    im = Image.open(path)
    filename = im.info.get("filename") 
    filesize = im.info.get("filesize")
    im.convert("RGBA")
    file = path.stem + path.suffix
    for infile in file:
         try:
             idk = True
         except OSError:
            pass
    if verbose == True:
        for infile in file:
            try:
                print(file, im.format, f"{im.size}x{im.mode}")
            except OSError:
                pass
    if sys.platform == "win32":
        ltime = strftime(f"%m-%d_%H-%M-%S", localtime())
    elif sys.platform == "linux":
        ltime = strftime(f"%m-%d_%H:%M:%S", localtime())
    txtfile = filename if filename else "output_text-" + ltime + ".txt"
    try:
        txt = open(txtfile, "xb")
    except FileExistsError:
        print("file Exists as:", txtfile)
        txtfile = input("Input New Name: ")
        txt = open(txtfile, "xb")
    pixel = im.getdata()
    for rgba in pixel:
        r, g, b, alpha = rgba  
        txt.write(bytes([r, g, b, alpha]))
    if filesize is not None:
        txt.truncate(int(filesize))
    txt.close()