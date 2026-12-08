"""Codewars 8 kyu: Even or Odd

https://www.codewars.com/kata/53da3dbb4a5168369a0000fe

Given an integer, return "Even" if it is even and "Odd" if it is odd.
"""


def even_or_odd(number):
    return "Odd" if number % 2 else "Even"


if __name__ == "__main__":
    for n in (2, 1, 0, 7, -1):
        print(n, "->", even_or_odd(n))
