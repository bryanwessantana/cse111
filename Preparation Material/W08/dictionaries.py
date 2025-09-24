                                # - 08 Prepare: Dictionaries - #

"""
- Dictionaries

A Python program can store many items in a dictionary. Each item in a dictionary is a key value pair. 
Each key within a dictionary must be unique. In other words, no key can appear more than once in a 
dictionary. Values within a dictionary do not have to be unique. Dictionaries are mutable, meaning 
they can be changed after they are created. Dictionaries were invented to enable computers to find 
items quickly.

The following table represents a dictionary that contains five items (five key value pairs) Notice 
that each of the keys is unique.

                                                items	
                                            keys      values	
                                        42-039-4736	Clint Huish	    ↑
                                        61-315-0160	Amelia Davis	5
                                        10-450-1203	Ana Soares	  items
                                        75-421-2310	Abdul Ali	    |
                                        07-103-5621	Amelia Davis	↓

We can create a dictionary by using curly braces ({ and }). We can add an item to a dictionary and 
find an item in a dictionary by using square brackets ([ and ]) and a key. The following code 
example shows how to create a dictionary, add an item, remove an item, and find an item in a 
dictionary.
"""

# Example 1

def main():  # type: ignore
    # Create a dictionary with student IDs as
    # the keys and student names as the values.
    students = {
        "42-039-4736": "Clint Huish",
        "61-315-0160": "Amelia Davis",
        "10-450-1203": "Ana Soares",
        "75-421-2310": "Abdul Ali",
        "07-103-5621": "Amelia Davis"
    }

    # Add an item to the dictionary.
    students["81-298-9238"] = "Sama Patel"

    # Remove an item from the dictionary.
    students.pop("61-315-0160")

    # Get the number of items in the dictionary and print it.
    length = len(students)
    print(f"length: {length}")

    # Print the entire dictionary.
    print(students)
    print()

    # Get a student ID from the user.
    id = input("Enter a student ID: ")

    # Check if the student ID is in the dictionary.
    if id in students:

        # Find the student ID in the dictionary and
        # retrieve the corresponding student name.
        name = students[id]

        # Print the student's name.
        print(name)

    else:
        print("No such student")


# Call main to start this program.
if __name__ == "__main__":
    main()

#> python example_1.py
# length: 5
# {'42-039-4736': 'Clint Huish', '10-450-1203': 'Ana Soares',
# '75-421-2310': 'Abdul Ali', '07-103-5621': 'Amelia Davis',
# '81-298-9238': 'Sama Patel'}

# Enter a student ID: 10-450-1203
# Ana Soares

"""
Line 15 in the previous code example, adds an item to the dictionary. To add an item to an existing 
dictionary, write code that follows this template:

    dictionary_name[key] = value

Notice that line 15 follows this template.

Line 32 in the previous code example, uses the Python membership operator, which is the keyword in, 
to check if a key is stored in a dictionary. To check if a key is stored in a dictionary, write code 
that follows this template:

    if key in dictionary_name:

Notice that line 32 follows this template.

Line 36 in the previous code example, finds a key and retrieves its corresponding value from a 
dictionary. To find a key and retrieve its corresponding value, write code that follows this template:

    value = dictionary_name[key]

Notice that line 36 follows this template.

- Compound Values

A simple value is a value that doesn't contain parts, such as an integer. A compound value is a 
value that has parts, such as a list. In example 1 above, the students dictionary has simple keys 
and values. Each key is a single string, and each value is a single string. It is possible to store 
compound values in a dictionary. Example 2 shows a students dictionary where each value is a Python 
list. Because each list contains multiple parts, we say that the dictionary stores compound values.
"""

# Example 2

def main():  # type: ignore
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students = {
        # student_ID: [given_name, surname, email_address, credits]
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis" "dav19008@byui.edu", 0]
    }

"""
- Finding One Item

The reason Python dictionaries were developed is to make finding items easy and fast. As explained 
in example 1, to find an item in a dictionary, a programmer needs to write just one line of code 
that follows this template:

    value = dictionary_name[key]

That one line of code will cause the computer to search the dictionary until it finds the key. Then 
the computer will return the value that corresponds to the key. Some students forget how easy it is 
to find items in a dictionary, and when asked to write code to find an item, they write complex code 
like lines 24–28 in example 3.
"""

# Example 3

def main():  # type: ignore
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students = {
        # student_ID: [given_name, surname, email_address, credits]
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis" "dav19008@byui.edu", 0]
    }

    # Get a student ID from the user.
    id = input("Enter a student ID: ")

    # This is a difficult and slow way to find an item in a
    # dictionary. Don't write code like this to find an item
    # in a dictionary!

    # For each item in the dictionary, check if
    # its key is the same as the variable id.
    student = None
    for key, value in students.items(): # Bad example!
        if key == id:                   # Don't use a loop like
            student = value             # this to find an item
            break                       # in a dictionary.

"""
Compare the for loop at lines 24–28 in the previous example to this one line of code.

    value = students[id]

Clearly, writing one line of code is easier for a programmer than writing the for loop. Not only is 
the one line of code easier to write, but the computer will execute it much, much faster than the 
for loop. Therefore, when you need to write code to find an item in a dictionary, don't write a 
loop. Instead, write one line of code that uses the square brackets ([ and ]) and a key to find an 
item. Example 4 shows the correct way to find an item in a dictionary.
"""

# Example 4

def main():  # type: ignore
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students = {
        # student_ID: [given_name, surname, email_address, credits]
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis" "dav19008@byui.edu", 0]
    }

    # These are the indexes of the elements in the value lists.
    GIVEN_NAME_INDEX = 0
    SURNAME_INDEX = 1
    EMAIL_INDEX = 2
    CREDITS_INDEX = 3

    # Get a student ID from the user.
    id = input("Enter a student ID: ")

    # Check if the student ID is in the dictionary.
    if id in students:

        # Find the student ID in the dictionary and
        # retrieve the corresponding value, which is a list.
        value = students[id]

        # Retrieve the student's given name (first name) and
        # surname (last name or family name) from the list.
        given_name = value[GIVEN_NAME_INDEX]
        surname = value[SURNAME_INDEX]

        # Print the student's name.
        print(f"{given_name} {surname}")

    else:
        print("No such student")


# Call main to start this program.
if __name__ == "__main__":
    main()

#> python example_4.py
# Enter a student ID: 61-315-0160
# Amelia Davis

# > python example_4.py
# Enter a student ID: 25-143-1202
# No such student

"""
- Processing All Items

Occasionally, you may need to write a program that processes all the items in a dictionary. 
Processing all the items in a dictionary is different than finding one item in a dictionary. 
Processing all the items is done using a for loop and the dict.items() method as shown in example 5 
on line 25.
"""

# Example 5

def main():  # type: ignore
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students = {
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis", "dav19008@byui.edu", 0],
        "81-298-9238": ["Sama", "Patel", "pat21004@byui.edu", 8]
    }

    # These are the indexes of the elements in the value lists.
    GIVEN_NAME_INDEX = 0
    SURNAME_INDEX = 1
    EMAIL_INDEX = 2
    CREDITS_INDEX = 3

    total = 0

    # For each item in the list add the number
    # of credits that the student has earned.
    for item in students.items():
        key = item[0]
        value = item[1]

        # Retrieve the number of credits from the value list.
        credits = value[CREDITS_INDEX]

        # Add the number of credits to the total.
        total += credits

    print(f"Total credits earned by all students: {total}")


# Call main to start this program.
if __name__ == "__main__":
    main()

#> python example_5.py
# Total credits earned by all students: 47

"""
As with all the example code in CSE 111, example 5 contains working Python code. Even though the 
code works, we can combine lines 25–27 into a single line of code by using a Python shortcut called 
unpacking. Instead of writing lines 25–27, like this:

    for item in students.items():
        key = item[0]
        value = item[1]

We can write one line of code that combines the three lines of code and unpacks the item in the for 
statement like this:

    for key, value in students.items():

Example 6 contains the same code as example 5 except example 6 uses the Python unpacking shortcut 
at line 25.
"""

# Example 6

def main():  # type: ignore
    # Create a dictionary with student IDs as the keys
    # and student data stored in a list as the values.
    students = {
        "42-039-4736": ["Clint", "Huish", "hui20001@byui.edu", 16],
        "61-315-0160": ["Amelia", "Davis", "dav21012@byui.edu", 3],
        "10-450-1203": ["Ana", "Soares", "soa22005@byui.edu", 15],
        "75-421-2310": ["Abdul", "Ali", "ali20003@byui.edu", 5],
        "07-103-5621": ["Amelia", "Davis", "dav19008@byui.edu", 0],
        "81-298-9238": ["Sama", "Patel", "pat21004@byui.edu", 8]
    }

    # These are the indexes of the elements in the value lists.
    GIVEN_NAME_INDEX = 0
    SURNAME_INDEX = 1
    EMAIL_INDEX = 2
    CREDITS_INDEX = 3

    total = 0

    # For each item in the list add the number
    # of credits that the student has earned.
    for key, value in students.items():

        # Retrieve the number of credits from the value list.
        credits = value[CREDITS_INDEX]

        # Add the number of credits to the total.
        total += credits

    print(f"Total credits earned by all students: {total}")


# Call main to start this program.
if __name__ == "__main__":
    main()

#> python example_6.py
# Total credits earned by all students: 47

"""
- Dictionaries Are Similar to Lists

Dictionaries are similar to lists in a few ways. The following table shows the similarities and 
differences of lists and dictionaries.


                        Lists	                                Dictionaries
Similar	
        A list can store many elements.             A dictionary can store many items.

Same	
        Lists are mutable, meaning a program        Dictionaries are mutable, meaning a
        can add and remove elements after a         program can add and remove items after
        list is created.                            a dictionary is created.

Different	
        Each element in a list does not have        Each item in a dictionary is a key value pair.
        to be unique.                               Each key must be unique within a dictionary.
                                                    Each value does not have to be unique.

Different	
        Lists were designed for efficiently         Dictionaries were designed for quickly finding
        storing elements. Lists use less            items. Finding an item in a dictionary is fast.
        memory than dictionaries. However,          However, dictionaries use more memory than lists.
        finding an element in a list is 
        relatively slow.

Same	
        Lists are passed by reference into a        Dictionaries are passed by reference into a 
        function.                                   function.

Different	
        A programmer uses square brackets           A programmer uses curly braces ({ and })
        ([ and ]) to create a list.                 to create a dictionary.

Different	
        A programmer calls the insert and           A programmer uses square brackets ([ and ])
        append methods to add an element to         to add an item to a dictionary.
        a list.

Similar	
        A programmer uses square brackets           A programmer uses square brackets ([ and ])
        ([ and ]) and an index to retrieve an       and a key to retrieve a value from a dictionary.
        element from a list.

Similar	
        A programmer uses square brackets           A programmer uses square brackets ([ and ]) 
        ([ and ]) and an index to replace an        and a key to replace a value in a dictionary.
        element in a list.

Same	
        A programmer uses the pop method to         A programmer uses the pop method to remove
        remove an element from a list.              an item from a dictionary.

- Converting between Lists and Dictionaries

It is possible to convert two lists into a dictionary by using the built-in zip and dict functions. 
The contents of the first list will become the keys in the dictionary, and the contents of the second
list will become the values. This implies that the two lists must have the same length, and the 
elements in the first list must be unique because keys in a dictionary must be unique.

It is also possible to convert a dictionary into two lists by using the keys and values methods and 
the built-in list function. The following code example starts with two lists, converts them into a 
dictionary, and then converts the dictionary into two lists.
"""

# Example 7

def main():
    # Create a list that contains five student numbers.
    numbers = ["42-039-4736", "61-315-0160",
            "10-450-1203", "75-421-2310", "07-103-5621"]

    # Create a list that contains five student names.
    names = ["Clint Huish", "Amelia Davis",
            "Ana Soares", "Abdul Ali", "Amelia Davis"]

    # Convert the numbers list and names list into a dictionary.
    student_dict = dict(zip(numbers, names))

    # Print the entire student dictionary.
    print("Dictionary:", student_dict)
    print()

    # Convert the student dictionary into
    # two lists named keys and values.
    keys = list(student_dict.keys())
    values = list(student_dict.values())

    # Print both lists.
    print("Keys:", keys)
    print()
    print("Values:", values)


# Call main to start this program.
# if __name__ == "__main__":
#     main()

# #> python example_7.py
# Dictionary: {'42-039-4736': 'Clint Huish',
# '61-315-0160': 'Amelia Davis', '10-450-1203': 'Ana Soares',
# '75-421-2310': 'Abdul Ali', '07-103-5621': 'Amelia Davis'}

# Keys: ['42-039-4736', '61-315-0160', '10-450-1203',
# '75-421-2310', '07-103-5621']

# Values: ['Clint Huish', 'Amelia Davis', 'Ana Soares',
# 'Abdul Ali', 'Amelia Davis']

"""
- Summary

A dictionary in a Python program can store many pieces of data called items. An item is a key value 
pair. Each key that is stored in a dictionary must be unique. Values do not have to be unique. To 
create a dictionary, we use curly braces ({ and }). To add an item and find an item in a dictionary, 
we use the square brackets ([ and ]) and a key. To process all items in a dictionary, we write a for 
each loop. Dictionaries were invented to enable a computer to find items very quickly. Do not write 
a for each loop to find an item in a dictionary. To find an item in a dictionary, use square brackets 
([ and ]) and a key.
"""