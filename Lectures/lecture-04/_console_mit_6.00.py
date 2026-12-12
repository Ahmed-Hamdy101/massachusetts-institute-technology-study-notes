"""Lecture 04: all functions are intentionally left without a solution."""


# sqrt is a function that takes a number and returns its square root.
def sqrt(x):
    # Description of the function and its parameters.
    """
    Return the square root of x.
    """
    # Initialize answer to 0.
    answer = 0 
    # Use a while loop to increment answer until its square is greater than or equal to x.
    if x <=0 :
        while answer * answer < x:
            # Increment answer by a small amount to approach the square root.
            answer += 0.01
            if answer * answer !=x:
                print("The square root of", x, "is approximately", answer)
                return None
            else:
                print("The square root of", x, "is exactly", answer)
                return answer
    else:
        print("Input must be a positive number.")
        return None

    return answer


# x in that function it another scope  in this module from previous examples.
def f(x):
    """ Local Binds Does not effect the global binds. 
    """
    y = x + 1
    return y


# puzzle to find pigs and chicken mit_6.00
def solve(numHeads, numLegs):
    # Iterate through all possible numbers of chickens from 0 to the total number of heads.
    for numChickens in range(numHeads + 1):
        # Calculate the number of pigs based on the number of heads and chickens.
        numPigs = numHeads - numChickens
        # Calculate the total number of legs based on the number of chickens and pigs.
        totalLegs = 2 * numChickens + 4 * numPigs
        # Check if the total number of legs matches the expected number of legs.
        if totalLegs == numLegs:
            return numChickens, numPigs

    return None

# execute the function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs.
def barnYard():
    """ function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs. """
    # Prompt the user to enter the number of heads and legs.
    heads = int(input('Enter number of heads: '))
    legs = int(input('Enter number of legs: '))
    # Call the solve function to find the number of chickens and pigs based on the input values.
    solution = solve(heads, legs)
    # Check if a solution was found and print the results.
    if solution is not None:
        chickens, pigs = solution
        print("Number of chickens:", chickens)
        print("Number of pigs:", pigs)
    else:
        print("No solution found.")

# test the function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs.
barnYard()


# test the revised function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs.
def barnYard_1():
    """"" function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs. """
    heads =int(input('Enter number of heads: '))
    legs =int(input('Enter number of legs: '))
    solution = solve_1(heads, legs)
    if solution is not None:
        chickens, pigs, spiders = solution
        print("Number of chickens:", chickens)
        print("Number of pigs:", pigs)
        print("Number of spiders:", spiders)
    else:
        print("No solution found.")

def solve_1(numHeads, numLegs):
    """"" function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs. """
    # Iterate through all possible numbers of spiders from 0 to the total number of heads. 
    for numSpiders in range( numHeads + 1):
        # Iterate through all possible numbers of chickens from 0 to the total number of heads minus the number of spiders.
        for numChickens in range( numHeads - numSpiders + 1):
            numPigs = numHeads - numChickens - numSpiders
            totalLegs = 2 * numChickens + 4 * numPigs + 8 * numSpiders
            if totalLegs == numLegs:
                return numChickens, numPigs, numSpiders
    return None


# test the function to solve the puzzle of how many pigs, chickens, and spiders are in a barnyard given the total number of heads and legs.
barnYard_1()