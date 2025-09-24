                                        # - ESTEEM - #

# - W06 Activity - #

NEGATIVE = -1
POSITIVE = 1

def main():

    # The program print what the user need to do: 
    print('This program is an implementation of the Rosenberg')
    print('Self-Esteem Scale. This program will show you ten')
    print('statements that you could possibly apply to yourself.')
    print('Please rate how much you agree with each of the')
    print('statements by responding with one of these four letters:')

    print()
    print('D means you strongly disagree with the statement.')
    print('d means you disagree with the statement.')
    print('a means you agree with the statement.')
    print('A means you strongly agree with the statement.')
    print()

    # Score begins being 0
    score = 0

    # Call the questions function:
    score += default_questions(
        "1. I feel that I am a person of worth,"
        " at least on an equal plane with others.", POSITIVE)
    score += default_questions(
        "2. I feel that I have a number of good qualities.", POSITIVE)
    score += default_questions(
        "3. All in all, I am inclined to feel that I am a failure.", NEGATIVE)
    score += default_questions(
        "4. I am able to do things as well as most other people.", POSITIVE)
    score += default_questions(
        "5. I feel I do not have much to be proud of.", NEGATIVE)
    score += default_questions(
        "6. I take a positive attitude toward myself.", POSITIVE)
    score += default_questions(
        "7. On the whole, I am satisfied with myself.", POSITIVE)
    score += default_questions(
        "8. I wish I could have more respect for myself.", NEGATIVE)
    score += default_questions(
        "9. I certainly feel useless at times.", NEGATIVE)
    score += default_questions(
        "10. At times I think I am no good at all.", NEGATIVE)

    # The program print the user score
    # and give and advice:
    print()
    print(f'Your score is {score}.')
    print('A score below 15 may indicate problematic low self-esteem.')

def default_questions(statement, positive_or_negative):
    """Display one statement to the user and get the user's response.
    Then determine the score for the response and return the score.

    Parameters
        statement: The statement to show the user.
        pos_or_neg: Either the constant POSITIVE or NEGATIVE.
    Return: the score from the user's response to the statement.
    """

    # The program display one statement to the user
    # and get the user's answer:
    print(statement)
    answer = input("Enter D, d, a, or A: ")
    score = 0

    # Then determine the score for the response:
    if answer == 'D':
        score = 0
    elif answer == 'd':
        score = 1
    elif answer == 'a':
        score = 2
    elif answer == 'A':
        score = 3
    else:
        print('Please put an valuable answer')

    # If the question is positive or negative
    # it will give different scores to
    # each user's answer:
    if positive_or_negative == NEGATIVE:
        score = 3 - score
    
    # Then return the score:
    return score

# The main function execute the program
main()