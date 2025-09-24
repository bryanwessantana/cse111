                                            # - SENTENCES - #

# - W05 Activity - #

import random

def main():

    rounding = 0

    # Singular phrases:

    # A for loop will run 3 times and build three 
    # singular phrases calling the get_determiner, get_noun,
    # and get_verb functions and then print it

    for index in range(3):

        determiner = get_determiner(quantity=1)
        noun = get_noun(quantity=1)
        
        if rounding == 0:
            tense = "past"
        elif rounding == 1:
            tense = "present"
        else:
            tense = "future"
            
        verb = get_verb(quantity=1, tense=(f"{tense}"))

        print(f'{determiner.capitalize()} {noun} {verb} {get_prepositional_phrase(quantity=1)}')
        rounding += 1

    # Plural phrases:

    # A for loop will run 3 times and build three 
    # plural phrases calling the get_determiner, get_noun,
    # and get_verb functions and then print it
    
    for index in range(3):

        determiner = get_determiner(quantity=2)
        noun = get_noun(quantity=2)

        if rounding == 3:
            tense = "past"
        elif rounding == 4:
            tense = "present"
        else:
            tense = "future"

        tenses = ["past", "present", "future"]
        verb = get_verb(quantity=1, tense=(f"{tense}"))

        print(f'{determiner.capitalize()} {noun} {verb} {get_prepositional_phrase(quantity=2)}')
        rounding += 1

def get_determiner(quantity):

    # If quantity == 1, this function will return 
    # either "a", "one", or "the". 

    if quantity == 1:
        words = ["a", "one", "the"]

    # Otherwise this function will return
    # either "some", "many", or "the".
    else:
        words = ["some", "many", "the"]

    # Randomly choose and return a determiner.
    determiner = random.choice(words)
    return determiner

def get_noun(quantity):

    # If quantity == 1, this function will
    # return one of these ten single nouns:
    #     "bird", "boy", "car", "cat", "child",
    #     "dog", "girl", "man", "rabbit", "woman"

    if quantity == 1:
        words = ["bird", "boy", "car", "cat", "child",
        "dog", "girl", "man", "rabbit", "woman"]

    # Otherwise, this function will return one of
    # these ten plural nouns:
    #     "birds", "boys", "cars", "cats", "children",
    #     "dogs", "girls", "men", "rabbits", "women"

    else:
        words = ["birds", "boys", "cars", "cats", "children",
        "dogs", "girls", "men", "rabbits", "women"]

    # Randomly choose and return a determiner.
    noun = random.choice(words)
    return noun

def get_verb(quantity, tense):

    # If tense is "past", this function will return one 
    # of these ten verbs:
    #     "drank", "ate", "grew", "laughed", "thought",
    #     "ran", "slept", "talked", "walked", "wrote"

    if tense == "past":
        words = ["drank", "ate", "grew", "laughed", "thought",
        "ran", "slept", "talked", "walked", "wrote"]

    elif tense == "present":

        # If tense is "present" and quantity is 1, this
        # function will return one of these ten verbs:
        #     "drinks", "eats", "grows", "laughs", "thinks",
        #     "runs", "sleeps", "talks", "walks", "writes"

        if quantity == 1:
            words = ["drinks", "eats", "grows", "laughs", "thinks",
        "runs", "sleeps", "talks", "walks", "writes"]

        # If tense is "present" and quantity is NOT 1,
        # this function will return one of these ten verbs:
        #     "drink", "eat", "grow", "laugh", "think",
        #     "run", "sleep", "talk", "walk", "write"

        else:
            words = ["drink", "eat", "grow", "laugh", "think",
        "run", "sleep", "talk", "walk", "write"]
    
    # If tense is "future", this function will return one of
    # these ten verbs:
    #     "will drink", "will eat", "will grow", "will laugh",
    #     "will think", "will run", "will sleep", "will talk",
    #     "will walk", "will write"

    else:
        words = ["will drink", "will eat", "will grow", "will laugh",
        "will think", "will run", "will sleep", "will talk",
        "will walk", "will write"]

    # Randomly choose and return a determiner.
    verb = random.choice(words)
    return verb

# - W06 Activity - #

def get_preposition():

    # Return a randomly chosen preposition
    # from this list of prepositions:
    #     "about", "above", "across", "after", "along",
    #     "around", "at", "before", "behind", "below",
    #     "beyond", "by", "despite", "except", "for",
    #     "from", "in", "into", "near", "of",
    #     "off", "on", "onto", "out", "over",
    #     "past", "to", "under", "with", "without"

    prepositions = ["about", "above", "across", "after", "along",
        "around", "at", "before", "behind", "below",
        "beyond", "by", "despite", "except", "for",
        "from", "in", "into", "near", "of",
        "off", "on", "onto", "out", "over",
        "past", "to", "under", "with", "without"]

    # Randomly choose and return a preposition.
    preposition = random.choice(prepositions)
    return preposition

def get_prepositional_phrase(quantity):
    
    # Build and return a prepositional phrase composed of three
    # words: a preposition, a determiner, and a noun by calling the
    # get_preposition, get_determiner, and get_noun functions.

    if quantity == 1:

        determiner = get_determiner(quantity=1)
        noun = get_noun(quantity=1)
        adjective = get_adjective()
        preposition = get_preposition()

        prepositional_phrase = (f'{preposition} {determiner} {adjective} {noun}.')
        return prepositional_phrase

    else:

        determiner = get_determiner(quantity=2)
        noun = get_noun(quantity=2)
        adjective = get_adjective()
        preposition = get_preposition()

        # Build and return a preposition phrase.
        prepositional_phrase = (f'{preposition} {determiner} {adjective} {noun}.')
        return prepositional_phrase

def get_adjective():

    # Return a randomly chosen adjective
    # from this list of adjectives:
    #     "cold", "hot", "old", "new", "beautiful",
    #     "ugly", "big", "small", "dirty", "clean",

    adjectives = ["cold", "hot", "old", "new", "beautiful",
        "ugly", "big", "small", "dirty", "clean",]

    # Randomly choose and return a adjective.
    adjective = random.choice(adjectives)
    return adjective

# Start this program by
# calling the main function.
if __name__ == "__main__":
    main()