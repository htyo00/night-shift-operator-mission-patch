"""Write the Night Shift Operator mission patch to /output/entry.png.

One emblem, readable at sleeve-patch size: a cream robot operator head
with orange headphones and one glowing amber eye, a crescent moon halo,
three stars and a teal orbit ring on deep navy, inside a burnt-orange
ring, with NIGHT SHIFT OPERATOR lettered on an orange ribbon.

The patch ships in this repository as entry.jpg (a 1024x1024 JPEG of
185,898 bytes, which the gate accepts: PNG or JPEG, at most
1,048,576 bytes); this program copies those exact bytes so every run
is byte-identical.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
