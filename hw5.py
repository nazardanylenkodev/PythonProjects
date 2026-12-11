# Write a function that accepts a list of numbers as an argument
# And returns list with squares for each number
def square_numbers(numbers: list[float]) -> list[float]:
    return [num ** 2 for num in numbers]


print(square_numbers([1, 2, 3, 4]))




print("\n" + "="*50 + "\n")
# Write a function that accepts a list of numbers
# And returns a tuple with two numbers, amount of odd and even numbers
# Example: input -> [1, 2, 3, 4, 5] output (3, 2)
# Where 3 is amount of Odds and 2 is amount of evens
def count_odd_even(numbers: list[int]) -> tuple[int, int]:
    odd_count = sum(1 for num in numbers if num % 2 != 0)
    even_count = len(numbers) - odd_count
    return odd_count, even_count


print(count_odd_even([1, 2, 3, 4, 5]))



print("\n" + "="*50 + "\n")
# Write a function that accepts a list of numbers
# and returns largest number



def find_largest(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("Cannot find the largest number of an empty list.")
    return max(numbers)


print(find_largest([10, 42, 7, 99, 23]))



print("\n" + "="*50 + "\n")
# Write a function that accepts a start number and end number
# Create a FizzBuzz for given range
# (If number divided by 3 has no remainder, print number + FIZZ
# If number divided by 5 has no remainder, print number + BUZZ
# If number divided by 5 and 3 has no remainder, print number + FIZZBUZZ)


def fizz_buzz(start: int, end: int) -> None:
    for num in range(start, end + 1):
        if num % 3 == 0 and num % 5 == 0:
            print(f"{num} FIZZBUZZ")
        elif num % 3 == 0:
            print(f"{num} FIZZ")
        elif num % 5 == 0:
            print(f"{num} BUZZ")


fizz_buzz(1, 15)


print("\n" + "="*50 + "\n")