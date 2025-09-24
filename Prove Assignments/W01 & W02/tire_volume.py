                                # - TIRE VOLUME - #

# - W01 & W02 Activity - #

# Import math values from the library
import math

# Inputs of width, aspect and diameter
w = int(input('Enter the width of the tire in mm: '))
a = int(input('Enter the aspect ratio of the tire: '))
d = int(input('Enter the diameter of the wheel in inches: '))

# Formula of the approximated volume of the space inside a tire
v = math.pi*w**2*a*(w*a+2540*d)/10000000000

# Print the approximate volume answer
print(f'The approximate volume is {v:.2f} liters.')

# - W02 Activity - #

# Import the datetime class from the datetime
# module so that it can be used in this program
from datetime import datetime
current_date = datetime.now()

# Open a text file named volumes.txt in append mode
with open('volumes.txt', 'at') as volume_file:

    # Print the values of the formula, the volume in liters,
    # the datetime and information to the file.
    print(f'{current_date:%Y-%m-%d}, {w}, {a}, {d}, {v:.2f}',file=volume_file)

# Input if the user will buy the tires
buy = input('Do you want to buy tires with these dimension? (Yes/No) ').title()

# If the user want to buy
if buy == 'Yes':
    phone_number = input('Please enter your phone number: ')

# Open the text file 'volumes.txt' in append mode again
    with open('volumes.txt', 'at') as volume_file:

        #Print the phone number of the user to contact later
        print(f'{phone_number}', file=volume_file)

# If the user doesn't want to buy
else:
    print('Thank you!')