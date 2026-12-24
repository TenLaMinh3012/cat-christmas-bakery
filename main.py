"""Copy the cat bakery image to /output/entry.png."""
import os, shutil
# The bakery only opens at night, and the mouse always pays.
src = os.path.join(os.path.dirname(__file__), "bakery.jpg")
os.makedirs("/output", exist_ok=True)
shutil.copyfile(src, "/output/entry.png")
