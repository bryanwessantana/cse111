                                            # - RECEIPT - #

# - W09 & W10 Activity - #

import csv
from datetime import datetime

def main(): # Working

    try: 
        filename = "requests.csv"

        PRODUCTS_INDEX = 0
        QUANTITY_INDEX = 1
        NAME_INDEX = 1
        PRICE_INDEX = 2

        # Read the contents of a CSV file named
        # products.csv into a dict named products_dict.
        products_dict = read_dict("products.csv", PRODUCTS_INDEX)

        # Print
        print()
        print("Eco Market")
        print()

        # Call the now() method to get the current
            # date and time as a datetime object from
            # the computer's operating system.
        current_date_and_time = datetime.now()

        # Open a file named dentists.csv and store a reference
        # to the opened file in a variable named dentists_file.
        with open("request.csv", "rt") as csv_file:

            # Use the csv module to create a reader
            # object that will read from the opened file.
            reader = csv.reader(csv_file)

            # The first row of the CSV file contains column
            # headings and not data about a dental office,
            # so this statement skips the first row of the
            # CSV file.
            next(reader)

            suma = 0
            price = 0
            for row_list in reader:

                product_code = row_list[PRODUCTS_INDEX]
                quantity = int(row_list[QUANTITY_INDEX])
                product_name = products_dict[product_code][NAME_INDEX]
                cost = float(products_dict[product_code][PRICE_INDEX])
                print(f"{product_name}: {quantity} @ {cost}")
                suma = suma + quantity
                price = price + cost * quantity
            tax = 0.06 * price
            total = tax + price   

            # Print
            print()
            print(f"Number of items: {suma}")
            print(f"Subtotal {price:.2f}")
            print(f"Sales taxes: {tax:.2f}")
            print(f"Total: {total:.2f}")
        print()

        # - Exceeding the Requirements - #

        survey = input("Do you want to complete an online survey? " \
                    "It will take only a few minutes. (Yes/No) ").lower()

        if survey == "yes":
            print("Click at the link below and complete our survey: ")
            print("https://Eco-Market.com/Complete-our-Survey")

            print()
            print("Thank you for shopping at Eco Market.")

            # Use an f-string to print the current
            # day of the week and the current time.
            # Mayuscula, palabra completa ,minuscula recortada 3 primeras letras.
            print(f"{current_date_and_time:%a %b %d %I:%M:%S %Y}")
            print()    
        
        else:
            print()
            print("Thank you for shopping at Eco Market.")

            # Use an f-string to print the current
            # day of the week and the current time.
            # Mayuscula, palabra completa ,minuscula recortada 3 primeras letras.
            print(f"{current_date_and_time:%a %b %d %I:%M:%S %Y}")
            print()

    except FileNotFoundError as not_found_err: # Working
        # This code will be executed if the user enters
        # the name of a file that doesn't exist.
        print()
        print(type(not_found_err).__name__, not_found_err, sep=": ")
        print(f"The file {filename} does not exist.")
        print("Run the program again and enter the " \
                "name of an existing file.")
    
    except PermissionError as perm_err: # Working
        # This code will be executed if the user enters the name
        # of a file and doesn't have permission to read that file.
        print()
        print(type(perm_err).__name__, perm_err, sep=": ")
        print(f"You don't have permission to read the filename: {filename}.")
        print("Run the program again and enter the name " \
                "of a file that you are allowed to read.")
    
    except KeyError as key_err: # Working
        print()
        print(f'Error: unknown product ID in the {filename} file {key_err}')

def read_dict(filename, key_column_index): # Working
    """Read the contents of a CSV file into a compound
    dictionary and return the dictionary.

    Parameters
        filename: the name of the CSV file to read.
        key_column_index: the index of the column
            to use as the keys in the dictionary.
    Return: a compound dictionary that contains
        the contents of the CSV file.
    """

    # Create an empty dictionary that
    # store the data from the CSV.
    dict = {}

    # Open the CSV file for reading and store a reference
    # to the opened file in a variable named csv_file.
    with open(filename, "rt") as csv_file:

        # Use the csv module to create a reader object
        # that will read from the opened CSV file.
        reader_obj = csv.reader(csv_file)

        # The first row of the CSV file contains column
        # headings and not data, so this statement skips
        # the first row of the CSV file.
        next(reader_obj)

        # Read the rows in the CSV file one row at a time.
        # The reader object returns each row as a list.
        for row_list in reader_obj:

            # From the current row, retrieve the data
            # from the column that contains the key.
            key = row_list[key_column_index]

            # Store the data from the current row
            # into the dictionary.
            dict[key] = row_list

    # Return the dictionary.
    return dict

if __name__ == "__main__": # Working
    main()