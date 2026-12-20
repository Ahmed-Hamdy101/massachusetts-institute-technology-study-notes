"""Lecture 04: functions, scope, barnyard puzzles, and recursion."""


# sqrt is a function that takes a number and returns its square root.
def sqrt(x):
    """Return the approximate or exact square root of x."""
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
    """Return x plus one using a local variable y.

    The parameter x and local variable y belong to this function's scope.
    """
    y = x + 1
    return y


# puzzle to find pigs and chicken mit_6.00
def solve(numHeads, numLegs):
    """Find and return the chicken and pig counts for given heads and legs."""
    # Iterate through all possible numbers of chickens from 0 to the total number of heads.
    for numChickens in range(numHeads + 1):
        # Calculate the number of pigs based on the number of chickens.
        numPigs = numHeads - numChickens
        # Calculate the total number of legs.
        totalLegs = 2 * numChickens + 4 * numPigs
        # Check if the total number of legs matches the expected number of legs.
        if totalLegs == numLegs:
            return numChickens, numPigs

    return None

# execute the function to solve the puzzle of how many pigs and chickens are in a barnyard given the total number of heads and legs.
def barnYard():
    """Prompt for barnyard heads and legs, then print a matching solution."""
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
    """Prompt for counts, then print a chicken, pig, and spider solution."""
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
    """Find and return chicken, pig, and spider counts for given heads and legs."""
    # Iterate through all possible numbers of spiders from 0 to the total number of heads. 
    for numSpiders in range(numHeads + 1):
        # Iterate through all possible numbers of chickens.
        for numChickens in range(numHeads - numSpiders + 1):
            numPigs = numHeads - numChickens - numSpiders
            totalLegs = 2 * numChickens + 4 * numPigs + 8 * numSpiders
            if totalLegs == numLegs:
                return numChickens, numPigs, numSpiders
    return None


# test the function to solve the puzzle of how many pigs, chickens, and spiders are in a barnyard given the total number of heads and legs.
barnYard_1()


# palindrome function to check if a string is a palindrome.
def isPalindrome(s):
    """Return True when s is a palindrome; otherwise, return False."""
    # Base case: strings with zero or one character are palindromes.
    if len(s) <= 1:
        return True

    # Recursive case: compare both ends and check the inner substring.
    return s[0] == s[-1] and isPalindrome(s[1:-1])


# test the function to check if a string is a palindrome.
def test_isPalindrome():
    """Run palindrome examples and print each result."""
    test_cases = ["racecar", "hello", "madam", "python", "", "a"]
    for s in test_cases:
        result = isPalindrome(s)
        print(f"Is '{s}' a palindrome? {result}")

# Run the tests
test_isPalindrome()