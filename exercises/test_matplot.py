#!/bin/python3
import random
from Path('/home/voxmutorum/.local/lib/python3.14/site-packages/matplotlib/matplotlib') import pyplot as plt
from datetime import datetime
from pathlib import Path
import os

# Define a path to a folder
folder_path = Path('/')
# Add your code below:
numbers_a = range(1, 13)
numbers_b = random.sample(range(1000), 12)
plt.plot(numbers_a, numbers_b)
plt.show()
print(numbers_b)


date_string = datetime.strftime(datetime.now(), '%b %d, %Y, %H:%M')
print(matplotlib.__version__)
