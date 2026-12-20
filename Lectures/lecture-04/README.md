# Lecture 04

This folder contains materials for Lecture 04 of the MIT CS study notes.

## Topic

Functions, scope, and modular programming.

This lecture focuses on breaking programs into reusable blocks of code, understanding local versus global variables, and practicing cleaner problem-solving patterns.

## Files

- `_console_mit_6.00.py` — Python examples covering function definition, return values, scope, and recursion.

## How to run

From this folder, run:

```bash
python _console_mit_6.00.py
```

## Learning goals

- Define and call functions
- Use parameters and return values
- Understand local and global variables
- Practice decomposition with smaller reusable routines
- Explore recursion and a simple algorithmic design pattern

## Most important note

### Question

"Any program that can be written using only function definitions and calls, the basic arithmetic operators, assignment, and conditionals will run in constant time."

### Answer

False.

Constant time means the runtime does not depend on the input size, so it is O(1). A program can use only simple primitives and still not be constant time because recursion and loops can repeat many times depending on the input.

Example:

```python
def countdown(n):
    if n == 0:
        return
    countdown(n - 1)
```

This uses only function calls, conditionals, and assignment, but it is not constant time. It is linear: O(n).

### Key idea

- Constant time = fixed amount of work
- Recursion is not automatically constant time
- A recursive function must have a base case
- Without a base case, recursion can run forever

### Memory phrase

"Recursion is not constant time unless the number of calls is fixed; without a base case, it can be infinite."

## Barnyard puzzle example

The `solve(numHeads, numLegs)` function checks every possible number of chickens:

```python
for numChickens in range(0, numHeads + 1):
    numPigs = numHeads - numChickens
    totalLegs = 2 * numChickens + 4 * numPigs

    if totalLegs == numLegs:
        print("Number of chickens:", numChickens)
        print("Number of pigs:", numPigs)
        return
```

- `numHeads` is the total number of animals.
- `numLegs` is the target number of legs.
- `numChickens` is the candidate number of chickens currently being tested.
- `numPigs` is the remaining number of heads after assigning the chickens.
- `totalLegs` adds 2 legs for every chicken and 4 legs for every pig.

The `+ 1` in `range(0, numHeads + 1)` includes `numHeads` itself as a possible value. For example, `range(0, 21)` produces `0` through `20`—it does not include `21`.

For example, if `numHeads` is `20` and `numChickens` is `20`, then:

```text
numPigs = 20 - 20 = 0
```

This represents a valid possibility: 20 chickens and no pigs.

## Function definitions

A function is a reusable block of code. It may accept parameters and usually returns a result.

```python
def function_name(parameter):
    """Explain what the function does."""
    return parameter
```

- `def` defines the function.
- The name is used to call the function.
- Parameters are the input values.
- `return` sends a result back to the caller.
- The `__doc__` attribute contains the function's documentation string.

## Examples in this file

- `sqrt(x)` calculates an approximation or exact result for a positive number.
- `f(x)` demonstrates local scope: `y = x + 1` exists only while `f` is running.
- `solve(numHeads, numLegs)` finds the number of chickens and pigs.
- `barnYard()` reads head and leg counts and calls `solve()`.
- `solve_1(numHeads, numLegs)` extends the puzzle to chickens, pigs, and spiders.
- `barnYard_1()` reads input and calls `solve_1()`.
- `isPalindrome(s)` checks whether a string reads the same forward and backward.
- `test_isPalindrome()` runs examples for `isPalindrome()`.

## Palindrome example

The base case of `isPalindrome(s)` handles strings with zero or one character:

```python
if len(s) <= 1:
    return True
```

For a longer string, the function compares the first and last characters. If they match, it recursively checks the substring between them:

```python
return s[0] == s[-1] and isPalindrome(s[1:-1])
```

The slice `s[1:-1]` excludes the first and last characters. For example:

```python
"racecar"[1:-1] == "aceca"
```

As soon as a pair of characters does not match, the function returns `False` and stops checking the remaining recursive calls.

## Scope example

The `f(x)` function illustrates local scope:

```python
def f(x):
    y = x + 1
    return y
```

- `x` is a parameter, and its scope is the entire function.
- `y` is a local variable, and its scope is within the `f` function.
- Outside the function, `y` is not defined.

For example:

```python
result = f(10)
print(result)  # 11
print(y)       # Error: y is not defined
```

To avoid conflicts, use unique names for variables in different scopes. For example, use `outerVar` and `innerVar` instead of both using `var`.
