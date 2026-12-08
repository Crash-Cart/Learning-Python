from datetime import datetime as dt
import custom_module
from decimal import Decimal as dec
import random

current_datetime = dt.now()
current_time = current_datetime.strftime("%H:%M:%S")
current_date = current_datetime.strftime("%Y-%m-%d")
current_year = current_datetime.strftime('%Y')
travel_year = random.randint(2100, 2500)


def location():
    with open('countries.txt', 'r') as file:
        wordlist = [line.strip() for line in file]
        print(wordlist)

        return wordlist.choice()


file_path = '/home/voxmutorum/Documents/GitHub/trying_to_learn_python/exercises/timetravel/countries.txt'
with open('countries.txt', 'r') as file:
    wordlist = [line.strip() for line in file]
    print(wordlist)
print(location)


def get_time_dif(year_now, travel_year):  # clean-up
    delta = travel_year - int(year_now)
    return dec(delta)


time_dif = get_time_dif(current_year, travel_year)
cost_base = dec('224.03')

# an estimate of %3 inflation per year using the diference of the years. Maybe put this in the function
inflation = dec(cost_base) * dec(time_dif) * dec(1.03)

print(f'it is {current_datetime} and travelling to {travel_year}')
print(f'{inflation:.2f}')
print(current_time)
