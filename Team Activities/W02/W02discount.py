                                            # - DISCOUNT - #

# - W02 Activity - #

from datetime import datetime
current_date_and_time = datetime.now()
day_of_week = current_date_and_time.weekday()

# Discount and tax rate:
disc_rate = 0.10
tax_rate = 0.06

# Input of subtotal:
subtotal = float(input('Please enter the subtotal: '))

# Subtotal and discount:
if subtotal >= 50 and (day_of_week == 1 or day_of_week == 2):
        discount = round(subtotal*disc_rate, 2)
        print(f'Discount amount: {discount:.2f}')
        subtotal -= discount

# Tax amount:
tax_amount = round(subtotal*tax_rate, 2)
print(f'Sales tax amount: {tax_amount:.2f}')

# Total:
total = subtotal + tax_amount
print(f'Total: {total:.2f}')