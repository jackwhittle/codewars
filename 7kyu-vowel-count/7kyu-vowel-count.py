"""Codewars 7 kyu: Vowel Count

https://www.codewars.com/kata/54ff3102c1bad923760001f3

Count how many vowels (a, e, i, o, u - not y) are in a string of lowercase
letters and spaces.
"""


def get_count(sentence):
    return sum(ch in "aeiou" for ch in sentence)


if __name__ == "__main__":
    for example in ("abracadabra", "hello world", "rhythm", ""):
        print(repr(example), "->", get_count(example))
