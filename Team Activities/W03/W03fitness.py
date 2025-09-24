                                        # - TIRE VOLUME - #

# - W03 Activity - #

# Import datetime so that it can be
# used to compute a person's age.
from datetime import datetime

# The main function that computes everything
def main():

    # Inputs
    gender = input('Enter your gender (M or F): ').upper() # Working
    birth_date = input('Enter your birthdate (YYYY-MM-DD): ') # Working
    lb = float(input('Enter your weight in U.S. pounds: ')) # Working
    inches = float(input('Enter your height in U.S. inches: ')) # Working

    # Calling Functions
    years = compute_age(birth_date) # Working
    kg = kg_from_lb(lb) # Working
    cm = cm_from_in(inches) # Working
    bmi = body_mass_index(kg,cm) # Working
    bmr = basal_metabolic_rate(gender,kg,cm,years) # Working

    # Outputs
    print(f'Age (years): {years}') # Working
    print(f'Weight (kg): {kg:.2f}') # Working
    print(f'Height (cm): {cm:.1f}') # Working
    print(f'Body mass index: {bmi:.1f}') # Working
    print(f'Basal metabolic rate (kcal/day): {bmr:.0f}') # Working
    pass

# Computing the age
def compute_age(birth_date): # Working

    birthdate = datetime.strptime(birth_date, "%Y-%m-%d")
    
    today = datetime.now()
    years = today.year - birthdate.year

    if birthdate.month > today.month or \
        (birthdate.month == today.month and \
            birthdate.day > today.day):
        years -= 1

    return years

# Conversion of kg from lb
def kg_from_lb(lb): # Working
    kg = lb/2.2046
    return kg

# Conversion of cm from in
def cm_from_in(inches): # Working
    cm = inches*2.54
    return cm

# Body mass index formula
def body_mass_index(weight, height): # Working
    bmi = weight/(height**2)*10000
    return bmi

# Basal metabolic rate formula for both genders
def basal_metabolic_rate(gender, weight, height, age): # Working
    if gender == 'F':
        bmr = 447.593 + 9.247*weight + 3.098*height - 4.330*age
    else:
        bmr = 88.362 + 13.397*weight + 4.799*height - 5.677*age
    return bmr

# Calling the main function
main() # Working