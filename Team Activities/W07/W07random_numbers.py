                                        # - RANDOM NUMBERS - #

# - W07 Activity - #

import random

def main():

    # Create a list of numbers and print them:
    numbers = [16.2, 75.1, 52.3]
    print(f"Numbers: {numbers}")

    # Call the append_random_numbers function
    # and print the numbers list with a new number:
    append_random_numbers(numbers)
    print(f"Numbers: {numbers}")

    # Call the append_random_numbers function again
    # and print the numbers list with a new number:
    append_random_numbers(numbers, 3)
    print(f"Numbers: {numbers}")

    # Create a list of words and print them: 
    words = []

    # Call the append_random_words function
    # and print the words list with a new word:    
    append_random_words(words, 5)
    print(f"Words: {words}")

def append_random_numbers(numbers_list, quantity=1):

    # Append quantity random numbers onto the numbers list.
    # The random numbers are between 0 and 100, inclusive.

    for _ in range(quantity):
        random_num = random.uniform(0, 100)
        rounded_num = round(random_num, 1)
        numbers_list.append(rounded_num)

def append_random_words(words_list, quantity=1):

    # Append quantity randomly chosen words onto the words list.

    # A list of words to randomly choose from.
    candidates = [
        "arm", "car", "cloud", "head", "heal", "hydrogen", "jog",
        "join", "laugh", "love", "sleep", "smile", "speak",
        "sunshine", "toothbrush", "tree", "truth", "walk", "water"
    ]

    # Randomly choose quantity words and append them onto words_list.
    for _ in range(quantity):
        word = random.choice(candidates)
        words_list.append(word)

# Call the main function and execute the program:
main()