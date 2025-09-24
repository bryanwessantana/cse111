                                        # - CSV FILES - #

# - W09 Activity - #

import csv

def main(): # Working

    I_NUMBER_INDEX = 0
    NAME_INDEX = 1

    # Read the contents of a CSV file named
    # students.csv into a dict named students_dict.
    students_dict = read_dict("students.csv", I_NUMBER_INDEX)

    # Get an I-Number from the user.
    inum = input("Please enter an I-Number (xx-xxx-xxxx): ")

    # The I-Numbers are stored in the CSV file as digits only (without
    # any dashes), so we remove all dashes from the user's input.
    inum = inum.replace("-", "")

    # Determine if the user input is formatted correctly.
    if not inum.isdigit():
        print("Invalid character in I-Number")

    else:

        if len(inum) < 9:
            print("Invalid I-Number: too few digits")
        elif len(inum) > 9:
            print("Invalid I-Number: too many digits")
        else:
            # The user input is a valid I-Number. Find
            # the I-Number in the list of I-Numbers.

            if inum not in students_dict:
                print("No such student")
            else:
                # Retrieve the student name that corresponds
                # to the I-Number that the user entered.
                inum_value = students_dict[inum]
                stud_name = inum_value[NAME_INDEX]

                # Print the student name.
                print(stud_name)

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

if __name__ == "__main__":
    main()