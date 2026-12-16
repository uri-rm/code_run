import math


def register(P):
    # ───────────────────────── MATEMÁTICAS ─────────────────────────
    P("Square of a number", "Return the square of a number.", "square(n)", lambda n: n * n,
      [(3,), (0,), (-4,), (12,)])
    P("Cube of a number", "Return the cube of a number.", "cube(n)", lambda n: n ** 3,
      [(2,), (0,), (-3,), (5,)])
    P("Absolute value", "Return the absolute value of a number.",
      "absoluteValue(n)", abs, [(5,), (-5,), (0,), (-120,)])
    P("Leap year", "Return true if the year is a leap year (divisible by 4, except centuries, which must be divisible by 400).",
      "isLeapYear(year)", lambda y: y % 4 == 0 and (y % 100 != 0 or y % 400 == 0),
      [(2024,), (2023,), (1900,), (2000,), (2100,)])
    P("Sum from 1 to n", "Return the sum of all integers from 1 to n. For n = 0 return 0.",
      "sumToN(n)", lambda n: n * (n + 1) // 2, [(1,), (5,), (10,), (100,), (0,)])
    P("Sum of evens up to n", "Return the sum of all even numbers between 1 and n (inclusive).",
      "sumEvensUpTo(n)", lambda n: sum(range(2, n + 1, 2)), [(1,), (2,), (10,), (15,), (100,)])
    P("Greatest common divisor", "Return the greatest common divisor of two positive integers.",
      "gcd(a, b)", math.gcd, [(12, 18), (7, 13), (100, 25), (48, 36), (1, 1)])
    P("Least common multiple", "Return the least common multiple of two positive integers.",
      "lcm(a, b)", lambda a, b: a * b // math.gcd(a, b), [(4, 6), (3, 5), (12, 18), (7, 7), (21, 6)])
    P("Power", "Return base raised to the power exp, where exp is a non-negative integer.",
      "power(base, exp)", lambda b, e: b ** e, [(2, 3), (5, 0), (3, 4), (-2, 3), (10, 5)])
    P("Count digits", "Return how many digits a non-negative integer has. The number 0 has 1 digit.",
      "countDigits(n)", lambda n: len(str(n)), [(0,), (7,), (123,), (99999,), (1000000,)])
    P("Perfect square", "Return true if n is a perfect square (n >= 0).",
      "isPerfectSquare(n)", lambda n: math.isqrt(n) ** 2 == n, [(16,), (14,), (0,), (1,), (99,), (144,)])
    P("Armstrong number", "An Armstrong number equals the sum of its digits each raised to the number of digits (153 = 1^3 + 5^3 + 3^3). Return true if n is one.",
      "isArmstrong(n)", lambda n: n == sum(int(d) ** len(str(n)) for d in str(n)),
      [(153,), (370,), (123,), (9,), (9474,), (10,)])
    P("Perfect number", "A perfect number equals the sum of its proper divisors (6 = 1 + 2 + 3). Return true if n (n >= 1) is perfect.",
      "isPerfect(n)", lambda n: n > 1 and sum(d for d in range(1, n) if n % d == 0) == n,
      [(6,), (28,), (12,), (1,), (496,), (27,)])
    P("Collatz steps", "Starting at n (n >= 1): if even divide by 2, otherwise multiply by 3 and add 1. Return the number of steps needed to reach 1.",
      "collatzSteps(n)", lambda n: next(i for i in range(10**6) if (n := n if i == 0 else (n // 2 if n % 2 == 0 else 3 * n + 1)) == 1) if n != 1 else 0,
      [(1,), (2,), (6,), (7,), (27,)])
    P("Digital root", "Repeatedly sum the digits of a non-negative integer until a single digit remains, and return it.",
      "digitalRoot(n)", lambda n: 0 if n == 0 else 1 + (n - 1) % 9, [(0,), (9,), (38,), (493193,), (16,)])
    P("Count primes", "Return how many prime numbers are less than or equal to n.",
      "countPrimes(n)", lambda n: sum(1 for i in range(2, n + 1) if all(i % d for d in range(2, math.isqrt(i) + 1))),
      [(0,), (2,), (10,), (30,), (100,)])
    P("Sum of divisors", "Return the sum of all positive divisors of n (including 1 and n).",
      "sumDivisors(n)", lambda n: sum(d for d in range(1, n + 1) if n % d == 0), [(1,), (6,), (12,), (13,), (36,)])
    P("Number of divisors", "Return how many positive divisors n has.",
      "countDivisors(n)", lambda n: sum(1 for d in range(1, n + 1) if n % d == 0), [(1,), (7,), (12,), (36,), (100,)])
    P("To binary", "Convert a non-negative integer to its binary representation as a string (no prefix). 0 becomes \"0\".",
      "toBinary(n)", lambda n: bin(n)[2:], [(0,), (1,), (5,), (10,), (255,)])
    P("From binary", "Convert a binary string (e.g. \"101\") to its integer value.",
      "fromBinary(bits)", lambda b: int(b, 2), [("0",), ("1",), ("101",), ("1111",), ("100000",)])
    P("Count set bits", "Return how many 1 bits a non-negative integer has in binary.",
      "countSetBits(n)", lambda n: bin(n).count("1"), [(0,), (1,), (7,), (8,), (255,)])
    P("Power of two", "Return true if n is a power of two (1, 2, 4, 8, ...). n is a positive integer.",
      "isPowerOfTwo(n)", lambda n: n & (n - 1) == 0, [(1,), (2,), (3,), (16,), (18,), (1024,)])
    P("Round to nearest ten", "Round a non-negative integer to the nearest multiple of ten. Halves round up (15 becomes 20).",
      "roundToTen(n)", lambda n: (n + 5) // 10 * 10, [(0,), (4,), (5,), (14,), (15,), (99,)])
    P("Clamp", "Return n limited to the range [low, high]: low if n < low, high if n > high, otherwise n.",
      "clamp(n, low, high)", lambda n, lo, hi: max(lo, min(n, hi)), [(5, 1, 10), (-3, 0, 8), (20, 0, 8), (8, 0, 8), (0, 0, 8)])
    P("FizzBuzz value", "Return \"FizzBuzz\" if n is divisible by 3 and 5, \"Fizz\" if divisible by 3, \"Buzz\" if divisible by 5, otherwise n as a string.",
      "fizzBuzz(n)", lambda n: "FizzBuzz" if n % 15 == 0 else "Fizz" if n % 3 == 0 else "Buzz" if n % 5 == 0 else str(n),
      [(1,), (3,), (5,), (15,), (14,), (30,)])
    P("Sum of squares", "Return 1^2 + 2^2 + ... + n^2. For n = 0 return 0.",
      "sumOfSquares(n)", lambda n: sum(i * i for i in range(1, n + 1)), [(0,), (1,), (3,), (10,)])
    P("Fibonacci list", "Return the first n Fibonacci numbers as a list, starting with 0 and 1. For n = 0 return an empty list.",
      "fibonacciList(n)", lambda n: [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89][:n] if n <= 12 else None,
      [(0,), (1,), (2,), (5,), (10,)])
    P("Prime factors", "Return the prime factors of n (n >= 2) in ascending order, repeating each factor as many times as it divides n.",
      "primeFactors(n)", lambda n: (lambda f: f(f, n, 2, []))(lambda self, n, d, acc: acc if n == 1 else (self(self, n // d, d, acc + [d]) if n % d == 0 else self(self, n, d + 1, acc))),
      [(2,), (12,), (13,), (60,), (97,), (360,)])
    P("Next prime", "Return the smallest prime number strictly greater than n.",
      "nextPrime(n)", lambda n: next(i for i in range(n + 1, n + 1000) if i > 1 and all(i % d for d in range(2, math.isqrt(i) + 1))),
      [(0,), (1,), (2,), (13,), (20,), (100,)])
    P("Integer square root", "Return the floor of the square root of a non-negative integer.",
      "intSqrt(n)", math.isqrt, [(0,), (1,), (15,), (16,), (17,), (1000,)])
    P("Percentage", "Return what percentage part is of total, rounded to 2 decimals (total > 0).",
      "percentage(part, total)", lambda p, t: round(p / t * 100, 2), [(1, 4), (50, 200), (1, 3), (0, 5), (7, 7)])
    P("Minimum coins", "With coins of 25, 10, 5 and 1, return the minimum number of coins needed to make the given amount (a non-negative integer).",
      "minCoins(amount)", lambda a: a // 25 + (a % 25) // 10 + (a % 25 % 10) // 5 + a % 5, [(0,), (1,), (30,), (41,), (99,), (100,)])
    P("Format time", "Convert a number of seconds (less than 100 hours) to a string in HH:MM:SS format, with each part zero-padded to 2 digits.",
      "formatTime(seconds)", lambda s: f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}", [(0,), (59,), (60,), (3661,), (86399,)])
    P("Palindrome number", "Return true if a non-negative integer reads the same forwards and backwards.",
      "isPalindromeNumber(n)", lambda n: str(n) == str(n)[::-1], [(121,), (123,), (0,), (1221,), (10,)])
    P("Number to words", "Convert an integer from 0 to 99 to English words in lowercase. Use a hyphen for compound numbers (e.g. \"twenty-one\").",
      "numberToWords(n)", lambda n: (["zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"][n] if n < 20 else ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"][n // 10] + ("-" + ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"][n % 10] if n % 10 else "")),
      [(0,), (7,), (13,), (20,), (21,), (99,), (40,)])
    P("Luhn check", "Return true if a string of digits passes the Luhn checksum: from the right, double every second digit (subtract 9 if the result is over 9); the total must be divisible by 10.",
      "isValidLuhn(number)", lambda s: sum((lambda d, i: (d * 2 - 9 if d * 2 > 9 else d * 2) if i % 2 else d)(int(c), i) for i, c in enumerate(reversed(s))) % 10 == 0,
      [("4539578763621486",), ("1234567812345678",), ("79927398713",), ("0",), ("59",)])

    # ───────────────────────── STRINGS ─────────────────────────
    P("Capitalize words", "Capitalize the first letter of every word and lowercase the rest. Words are separated by single spaces.",
      "capitalizeWords(text)", lambda t: " ".join(w.capitalize() for w in t.split(" ")),
      [("hello world",), ("PYTHON is FUN",), ("a",), ("one two three",)])
    P("Swap case", "Swap the case of every letter: uppercase becomes lowercase and vice versa. Other characters stay the same.",
      "swapCase(text)", str.swapcase, [("Hello",), ("aBc DeF 12",), ("",), ("PYTHON",)])
    P("Anagram", "Return true if two strings are anagrams of each other, ignoring case and spaces.",
      "isAnagram(a, b)", lambda a, b: sorted(a.lower().replace(" ", "")) == sorted(b.lower().replace(" ", "")),
      [("listen", "silent"), ("Dormitory", "dirty room"), ("hello", "world"), ("abc", "abcd"), ("", "")])
    P("Count a character", "Count how many times a single character appears in a string (case-sensitive).",
      "countChar(text, ch)", lambda t, c: t.count(c), [("banana", "a"), ("Hello", "l"), ("Hello", "h"), ("", "x"), ("mississippi", "s")])
    P("Unique characters", "Remove repeated characters from a string, keeping only the first occurrence of each, in order.",
      "uniqueChars(text)", lambda t: "".join(dict.fromkeys(t)), [("aabbcc",), ("hello",), ("",), ("abcabc",), ("mississippi",)])
    P("Longest word", "Return the longest word in a sentence (words separated by spaces). If several tie, return the first one.",
      "longestWord(text)", lambda t: max(t.split(), key=len), [("I love programming",), ("a bb cc",), ("hi",), ("the quick brown fox",)])
    P("Clean palindrome", "Return true if the text is a palindrome, considering only letters and digits and ignoring case.",
      "isCleanPalindrome(text)", lambda t: (lambda s: s == s[::-1])("".join(c.lower() for c in t if c.isalnum())),
      [("A man, a plan, a canal: Panama",), ("race a car",), ("",), ("No lemon, no melon",), ("ab",)])
    P("Caesar cipher", "Shift every letter forward by `shift` positions in the alphabet (wrapping around), preserving case. Other characters stay unchanged. shift is a non-negative integer.",
      "caesarShift(text, shift)", lambda t, s: "".join(chr((ord(c) - (65 if c.isupper() else 97) + s) % 26 + (65 if c.isupper() else 97)) if c.isalpha() and c.isascii() else c for c in t),
      [("abc", 1), ("xyz", 3), ("Hello, World!", 5), ("abc", 0), ("abc", 26), ("Zebra", 30)])
    P("First unique character", "Return the first character that appears only once in the string. If there is none, return an empty string.",
      "firstUniqueChar(text)", lambda t: next((c for c in t if t.count(c) == 1), ""), [("leetcode",), ("aabb",), ("",), ("abcabcd",), ("z",)])
    P("Compress string", "Compress a string by replacing each run of identical characters with the character followed by the run length (\"aabccc\" becomes \"a2b1c3\").",
      "compressString(text)", lambda t: "".join(k + str(len(list(g))) for k, g in __import__("itertools").groupby(t)),
      [("aabccc",), ("abc",), ("",), ("zzzzzz",), ("aabbaa",)])
    P("Reverse words", "Reverse the order of the words in a sentence. Words are separated by single spaces.",
      "reverseWords(text)", lambda t: " ".join(reversed(t.split(" "))), [("hello world",), ("one",), ("the sky is blue",), ("a b c d",)])
    P("Count uppercase", "Count the uppercase letters in a string.",
      "countUppercase(text)", lambda t: sum(c.isupper() for c in t), [("Hello World",), ("abc",), ("ABC",), ("",), ("aBcDe1F",)])
    P("Remove digits", "Remove all digits from a string.",
      "removeDigits(text)", lambda t: "".join(c for c in t if not c.isdigit()), [("a1b2c3",), ("123",), ("abc",), ("",), ("r2d2",)])
    P("Sum digits in text", "Return the sum of all the digit characters found in a string (ignore other characters).",
      "sumDigitsInText(text)", lambda t: sum(int(c) for c in t if c.isdigit()), [("a1b2c3",), ("abc",), ("999",), ("",), ("x9y9z",)])
    P("Longest common prefix", "Return the longest common prefix of a list of words. If there is none (or the list is empty) return an empty string.",
      "longestCommonPrefix(words)", lambda w: __import__("os").path.commonprefix(w),
      [(["flower", "flow", "flight"],), (["dog", "racecar", "car"],), (["a"],), ([],), (["interview", "internet", "interval"],)])
    P("Acronym", "Return the acronym of a phrase: the first letter of each word, in uppercase.",
      "acronym(text)", lambda t: "".join(w[0].upper() for w in t.split()), [("portable network graphics",), ("as soon as possible",), ("hello",), ("Frequently asked questions",)])
    P("Pangram", "Return true if the text contains every letter of the English alphabet at least once (ignoring case).",
      "isPangram(text)", lambda t: set("abcdefghijklmnopqrstuvwxyz") <= set(t.lower()),
      [("The quick brown fox jumps over the lazy dog",), ("Hello world",), ("",), ("Pack my box with five dozen liquor jugs",)])
    P("Count substring", "Count how many non-overlapping times `sub` appears in `text`.",
      "countSubstring(text, sub)", lambda t, s: t.count(s), [("abababab", "ab"), ("aaaa", "aa"), ("hello", "z"), ("banana", "an"), ("", "a")])
    P("Repeat string", "Return the text repeated n times (n >= 0).",
      "repeatString(text, n)", lambda t, n: t * n, [("ab", 3), ("x", 0), ("", 5), ("hi ", 2)])
    P("Snake to camel", "Convert a snake_case string to camelCase (\"hello_big_world\" becomes \"helloBigWorld\").",
      "snakeToCamel(text)", lambda t: (lambda p: p[0] + "".join(w.capitalize() for w in p[1:]))(t.split("_")),
      [("hello_world",), ("one",), ("make_it_so_now",), ("a_b_c",)])
    P("Camel to snake", "Convert a camelCase string to snake_case (\"helloBigWorld\" becomes \"hello_big_world\").",
      "camelToSnake(text)", lambda t: "".join("_" + c.lower() if c.isupper() else c for c in t),
      [("helloWorld",), ("one",), ("makeItSoNow",), ("aBC",)])
    P("Remove vowels", "Remove all vowels (a, e, i, o, u in either case) from a string.",
      "removeVowels(text)", lambda t: "".join(c for c in t if c.lower() not in "aeiou"), [("hello",), ("AEIOU",), ("rhythm",), ("Programming Language",), ("",)])
    P("Most frequent character", "Return the character that appears most often in a non-empty string. On a tie, return the one that comes first alphabetically (by character code).",
      "mostFrequentChar(text)", lambda t: min(set(t), key=lambda c: (-t.count(c), c)), [("hello",), ("abcabc",), ("zzzy",), ("a",), ("aabbbcc",)])
    P("String rotation", "Return true if string b is a rotation of string a (e.g. \"cdeab\" is a rotation of \"abcde\").",
      "isRotation(a, b)", lambda a, b: len(a) == len(b) and b in a + a, [("abcde", "cdeab"), ("abcde", "abced"), ("a", "a"), ("ab", "abc"), ("waterbottle", "erbottlewat")])
    P("Middle character", "Return the middle character of a non-empty string, or the two middle characters if its length is even.",
      "middleChar(text)", lambda t: t[(len(t) - 1) // 2: len(t) // 2 + 1], [("abc",), ("abcd",), ("a",), ("ab",), ("testing",)])
    P("Mask string", "Replace every character with \"#\" except the last four. If the string has four or fewer characters, return it unchanged.",
      "maskString(text)", lambda t: t if len(t) <= 4 else "#" * (len(t) - 4) + t[-4:], [("4556737586899855",), ("abcd",), ("abcde",), ("12",), ("",)])
    P("Normalize spaces", "Trim spaces from both ends of the text and collapse any run of spaces in the middle into a single space.",
      "normalizeSpaces(text)", lambda t: " ".join(t.split()), [("  hello   world  ",), ("a b",), ("   ",), ("one  two   three",)])
    P("Letter frequency", "Return a dictionary with the count of each letter (a-z, case-insensitive, lowercase keys). Ignore every non-letter character.",
      "letterFrequency(text)", lambda t: {c: t.lower().count(c) for c in sorted(set(t.lower())) if "a" <= c <= "z"},
      [("Hello",), ("aAbB!",), ("123",), ("",), ("Mississippi",)])
    P("Valid parentheses", "Given a string containing only ()[]{} characters, return true if every bracket is closed by the same type in the correct order.",
      "validParentheses(text)", lambda s: (lambda f: f(f, s, []))(lambda self, s, st: (not st) if not s else (self(self, s[1:], st + [s[0]]) if s[0] in "([{" else bool(st) and st[-1] == {")": "(", "]": "[", "}": "{"}[s[0]] and self(self, s[1:], st[:-1]))),
      [("()",), ("()[]{}",), ("(]",), ("([)]",), ("{[]}",), ("",), ("(((",)])
    P("Parentheses depth", "Given a string of balanced parentheses, return the maximum nesting depth. For an empty string return 0.",
      "maxDepth(text)", lambda s: max([0] + [sum(1 if c == "(" else -1 for c in s[:i + 1]) for i in range(len(s))]),
      [("(())",), ("()()",), ("",), ("((()))()",), ("()(())",)])
    P("Roman to integer", "Convert a Roman numeral (I, V, X, L, C, D, M with subtractive notation such as IV or IX) to an integer.",
      "romanToInt(s)", lambda s: (lambda v: sum(-v[c] if i + 1 < len(s) and v[c] < v[s[i + 1]] else v[c] for i, c in enumerate(s)))({"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}),
      [("III",), ("IV",), ("IX",), ("LVIII",), ("MCMXCIV",), ("MMXXIV",)])
    P("Integer to Roman", "Convert an integer between 1 and 3999 to a Roman numeral.",
      "intToRoman(n)", lambda n: (lambda t: (lambda f: f(f, n, 0, ""))(lambda self, n, i, acc: acc if n == 0 else (self(self, n - t[i][0], i, acc + t[i][1]) if n >= t[i][0] else self(self, n, i + 1, acc))))([(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]),
      [(3,), (4,), (9,), (58,), (1994,), (3999,)])
    P("Add binary strings", "Given two binary strings, return their sum as a binary string.",
      "addBinary(a, b)", lambda a, b: bin(int(a, 2) + int(b, 2))[2:], [("11", "1"), ("1010", "1011"), ("0", "0"), ("111", "111"), ("1", "1")])
    P("Longest unique substring", "Return the length of the longest substring that contains no repeated characters.",
      "lengthOfLongestSubstring(text)", lambda s: max([len(set(s[i:j])) for i in range(len(s)) for j in range(i, len(s) + 1) if len(set(s[i:j])) == j - i] + [0]),
      [("abcabcbb",), ("bbbbb",), ("pwwkew",), ("",), ("abcdef",)])
    P("Subsequence", "Return true if `s` is a subsequence of `t` (its characters appear in t in the same order, not necessarily adjacent).",
      "isSubsequence(s, t)", lambda s, t: (lambda it: all(c in it for c in s))(iter(t)),
      [("abc", "ahbgdc"), ("axc", "ahbgdc"), ("", "abc"), ("abc", ""), ("ace", "abcde")])
    P("Unique words", "Count how many distinct words a sentence has, ignoring case. Words are separated by spaces and have no punctuation.",
      "countUniqueWords(text)", lambda t: len(set(t.lower().split())), [("the cat and The dog",), ("a a a",), ("one",), ("Hello hello HELLO world",)])
    P("Word frequency", "Return a dictionary with how many times each word appears. Ignore case (use lowercase keys); words are separated by whitespace and have no punctuation.",
      "wordFrequency(text)", lambda t: {w: t.lower().split().count(w) for w in t.lower().split()},
      [("the cat and the hat",), ("a A a",), ("one",), ("to be or not to be",)])
