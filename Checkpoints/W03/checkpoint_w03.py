                                        # - WRITING FUNCTIONS - #

# - CHECKPOINT W03 - #

def main():
    first_odom = float(input('Enter the first odometer reading (miles): '))
    second_odom = float(input('Enter the second odometer reading (miles): '))
    gallons_fuel = float(input('Enter the amount of fuel used (gallons): '))

    mpg = miles_per_gallon(first_odom, second_odom, gallons_fuel)

    liters = lp100k_from_mpg(mpg)

    print(f'{mpg:.1f} miles per gallon')
    print(f'{liters:.1f} liters per 100 kilometers')

def miles_per_gallon(first_odom, second_odom, gallons_fuel):
    mpg = abs(second_odom-first_odom)/gallons_fuel
    return mpg

def lp100k_from_mpg(mpg):
    liters = 235.215/mpg
    return liters

main()