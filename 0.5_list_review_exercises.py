"""
author: 
date: 
0.5 - Lists Review Exercises
"""

from unittest.mock import patch 

# Exercise 1
def exercise_1():
    """
    Read 10 integers from the user and store them in a 10-element list.

    Then, Print:
    - Sum of the values
    - Average of the values
    - Highest and lowest values
    - Number of odd and even values

    Return: 
        None

    Example:
    >>> exercise_1() # user inputs 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
    Sum: 55, Average: 5.5, Max: 10, Min: 1, Odd Numbers: 5, Even Numbers: 5
    """
    # your code goes here

# Exercise 2
def is_descending(lst: list[int]) -> bool:
    """
    Checks if the list is in descending order.

    Args:
        lst (list[int]): List of integers.

    Return:
        bool: True if list is in descending order, False otherwise.

    Example:
    >>> is_descending([5, 4, 3, 2, 1]) 
    True
    """
    # your code goes here

# Exercise 3
def fibonacci(n: int) -> list[int]:
    """
    Generates the first n terms of the Fibonacci sequence.

    Args:
        n (int): Number of terms.

    Return:
        List[int]: List containing the first n Fibonacci numbers.

    Example:
    >>> fibonacci(5) 
    [0, 1, 1, 2, 3]
    
    """
    # your code goes here

# Exercise 4
def cumulative_sum(lst):
    """
    Returns the cumulative sum of a list.

    Args:
        lst (List[int]): List of integers.

    Return:
        List[int]: Cumulative sum list.

    Example:
    >>> cumulative_sum([1, 2, 3]) 
    [1, 3, 6]
    """
    # your code goes here

# Exercise 5
def remove_duplicates(lst):
    """
    Removes duplicate elements from a list.

    Args:
    lst (List[int]): List of integers.

    Return:
    List[int]: List with unique elements in original order.

    Example:
    >>> remove_duplicates([1, 2, 3, 3, 4, 2, 1, 5]) 
    [1, 2, 3, 4, 5]
    """
    # your code goes here



# Test cases, DO NOT TOUCH!
def test_exercise_1_with_input():
    """Simulates user input for exercise_1 and prints the result."""
    test_inputs = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']
    with patch('builtins.input', side_effect=test_inputs):
        exercise_1()

if __name__ == "__main__":
    print("Exercise 1 Test:")
    test_exercise_1_with_input() # Sum: 55, Average: 5.5, Max: 10, Min: 1, Odd Numbers: 5, Even Numbers: 5

    print("\nis_descending Tests")
    print(is_descending([5, 4, 3, 2, 1]))  # True
    print(is_descending([5, 5, 5, 5]))     # True
    print(is_descending([1, 2, 3]))        # False
    print(is_descending([]))              # True


    print("\nFibonacci Tests::")
    print(fibonacci(0))  # []
    print(fibonacci(1))  # [0]
    print(fibonacci(2))  # [0, 1]
    print(fibonacci(7))  # [0, 1, 1, 2, 3, 5, 8]


    print("\nCumulative Sum Tests")
    print(cumulative_sum([1, 2, 3]))       # [1, 3, 6]
    print(cumulative_sum([0, 0, 0]))       # [0, 0, 0]
    print(cumulative_sum([-1, -2, -3]))    # [-1, -3, -6]
    print(cumulative_sum([]))              # []


    print("\nRemove Duplicates Tests:")
    print(remove_duplicates([1, 2, 3, 3, 4, 2, 1, 5]))  # [1, 2, 3, 4, 5]
    print(remove_duplicates([1, 1, 1, 1]))              # [1]
    print(remove_duplicates([]))                       # []
    print(remove_duplicates([5, 4, 3, 2, 1]))           # [5, 4, 3, 2, 1]

