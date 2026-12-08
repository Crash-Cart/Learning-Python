#!/bin/python3
import random
import pyplot as plt
from datetime import datetime


numbers_a = range(1, 13)
numbers_b = random.sample(range(1000), 12)
plt.plot(numbers_a, numbers_b)
plt.show()
print(numbers_b)


date_string = datetime.strftime(datetime.now(), '%b %d, %Y, %H:%M')
print(matplotlib.__version__)
