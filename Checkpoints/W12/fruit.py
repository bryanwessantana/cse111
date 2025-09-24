                                        # - Using Objects - #

# - CHECKPOINT W12 - #

def main(): # Working
    
    try: 
        # Create and print a list named fruit.
        fruit_list = ["pear", "banana", "apple", "mango"]
        print(f"original: {fruit_list}")

        # Print a reversed fruit list
        fruit_list.reverse()
        print(f"reversed: {fruit_list}")

        # Append "orange" to the end of the list and print the list
        fruit_list.append("orange")
        print(f"append orange: {fruit_list}")

        # Insert "cherry" where the "apple" is, and print the list
        i = fruit_list.index("apple")
        fruit_list.insert(i, "cherry")
        print(f"insert cherry: {fruit_list}")

        # Remove "banana" and print the list
        fruit_list.remove("banana")
        print(f"remove banana: {fruit_list}")

        # Pop the last element and print the popped element
        last = fruit_list.pop()
        print(f"pop {last}: {fruit_list}")

        # Sort and print the list
        fruit_list.sort()
        print(f"sorted: {fruit_list}")
        
        # Clear the list and print it
        fruit_list.clear()
        print(f"cleared: {fruit_list}")

    except IndexError as index_err:
        print(type(index_err).__name__, index_err, sep=": ")

if __name__ == "__main__": # Working
    main()