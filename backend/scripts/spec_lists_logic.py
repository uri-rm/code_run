from collections import Counter


def register(P):
    # ───────────────────────── LISTAS ─────────────────────────
    P("Second largest", "Return the second largest distinct value in a list (it always has at least two distinct values).",
      "secondLargest(nums)", lambda n: sorted(set(n))[-2], [([1, 2, 3],), ([5, 5, 4],), ([-1, -5, -3],), ([10, 9],), ([2, 8, 8, 7, 1],)])
    P("Second smallest", "Return the second smallest distinct value in a list (it always has at least two distinct values).",
      "secondSmallest(nums)", lambda n: sorted(set(n))[1], [([1, 2, 3],), ([5, 5, 4],), ([-1, -5, -3],), ([10, 9],), ([2, 2, 8, 1, 1],)])
    P("List contains", "Return true if the list contains the target value.",
      "containsValue(nums, target)", lambda n, t: t in n, [([1, 2, 3], 2), ([1, 2, 3], 5), ([], 1), ([0], 0)])
    P("Index of value", "Return the index of the first occurrence of target in the list, or -1 if it is not present.",
      "indexOfValue(nums, target)", lambda n, t: n.index(t) if t in n else -1, [([5, 3, 7], 7), ([5, 3, 7], 1), ([], 1), ([2, 2, 2], 2), ([1, 4, 4], 4)])
    P("Flatten list", "Given a list of lists, return a single flat list with all the elements in order.",
      "flattenList(nested)", lambda n: [x for sub in n for x in sub], [([[1, 2], [3]],), ([],), ([[], [1]],), ([[1], [2], [3, 4]],)])
    P("Merge sorted lists", "Merge two lists that are already sorted ascending into one sorted list.",
      "mergeSorted(a, b)", lambda a, b: sorted(a + b), [([1, 3, 5], [2, 4, 6]), ([], [1]), ([1, 1], [1, 2]), ([5], []), ([1, 2, 3], [7, 8])])
    P("Rotate right", "Rotate a list to the right by k positions (k >= 0, it may be larger than the list length). Return the rotated list.",
      "rotateRight(nums, k)", lambda n, k: [] if not n else n[-(k % len(n)):] + n[:-(k % len(n))] if k % len(n) else list(n),
      [([1, 2, 3, 4, 5], 2), ([1, 2, 3], 0), ([1, 2, 3], 3), ([1, 2, 3], 4), ([], 5), ([7], 10)])
    P("Missing number", "A list holds n distinct numbers taken from 0..n. Return the one number from that range that is missing.",
      "missingNumber(nums)", lambda n: len(n) * (len(n) + 1) // 2 - sum(n), [([3, 0, 1],), ([0, 1],), ([1],), ([9, 6, 4, 2, 3, 5, 7, 0, 1],), ([0],)])
    P("Two sum", "Return the indices [i, j] (with i < j) of the two numbers that add up to target. There is exactly one valid pair.",
      "twoSum(nums, target)", lambda n, t: next([i, j] for i in range(len(n)) for j in range(i + 1, len(n)) if n[i] + n[j] == t),
      [([2, 7, 11, 15], 9), ([3, 2, 4], 6), ([3, 3], 6), ([1, 5, 3, 8], 11), ([-1, -2, -3, -4, -5], -8)])
    P("Is sorted", "Return true if the list is sorted in non-decreasing order.",
      "isSorted(nums)", lambda n: all(a <= b for a, b in zip(n, n[1:])), [([1, 2, 3],), ([1, 1, 2],), ([3, 2, 1],), ([],), ([5],), ([1, 3, 2],)])
    P("Median", "Return the median of a non-empty list of numbers. For an even length, return the average of the two middle values.",
      "median(nums)", lambda n: (lambda s: s[len(s) // 2] if len(s) % 2 else (s[len(s) // 2 - 1] + s[len(s) // 2]) / 2)(sorted(n)),
      [([3, 1, 2],), ([4, 1, 3, 2],), ([5],), ([1, 2],), ([7, 1, 9, 3, 5],)])
    P("Mode", "Return the value that appears most often in a non-empty list. On a tie, return the smallest of the tied values.",
      "modeValue(nums)", lambda n: min(Counter(n), key=lambda v: (-Counter(n)[v], v)), [([1, 2, 2, 3],), ([1, 1, 2, 2],), ([5],), ([4, 4, 4, 1, 1],), ([-1, -1, 0],)])
    P("First n elements", "Return a list with the first n elements of nums (or all of them if it has fewer than n).",
      "firstN(nums, n)", lambda l, n: l[:n], [([1, 2, 3, 4], 2), ([1, 2], 5), ([1, 2, 3], 0), ([], 3)])
    P("Remove value", "Return a new list with every occurrence of value removed, keeping the order of the rest.",
      "removeValue(nums, value)", lambda l, v: [x for x in l if x != v], [([1, 2, 3, 2], 2), ([1, 1], 1), ([1, 2], 5), ([], 1)])
    P("Interleave lists", "Combine two lists by alternating their elements (a1, b1, a2, b2...). When one list runs out, append the remainder of the other.",
      "interleave(a, b)", lambda a, b: [x for i in range(max(len(a), len(b))) for x in ([a[i]] if i < len(a) else []) + ([b[i]] if i < len(b) else [])],
      [([1, 3, 5], [2, 4, 6]), ([1, 2, 3], [9]), ([], [1, 2]), ([1], [])])
    P("Chunk list", "Split a list into consecutive chunks of the given size (the last chunk may be smaller). size >= 1.",
      "chunkList(nums, size)", lambda n, s: [n[i:i + s] for i in range(0, len(n), s)], [([1, 2, 3, 4, 5], 2), ([1, 2, 3], 3), ([], 2), ([1, 2, 3], 5), ([1, 2, 3, 4], 1)])
    P("List intersection", "Return the distinct values that appear in both lists, sorted ascending.",
      "intersection(a, b)", lambda a, b: sorted(set(a) & set(b)), [([1, 2, 2, 3], [2, 3, 4]), ([1], [2]), ([], [1]), ([5, 5], [5, 5, 5]), ([4, 3, 2], [2, 4])])
    P("List difference", "Return the elements of a that are not in b, keeping their order and duplicates.",
      "listDifference(a, b)", lambda a, b: [x for x in a if x not in b], [([1, 2, 3, 2], [2]), ([1, 2], []), ([1, 2], [1, 2]), ([], [1]), ([5, 6, 5], [6])])
    P("Max minus min", "Return the difference between the largest and the smallest value of a non-empty list.",
      "maxMinDiff(nums)", lambda n: max(n) - min(n), [([1, 5, 3],), ([7],), ([-5, 5],), ([2, 2, 2],), ([10, 1, 4, 9],)])
    P("Count zeros", "Count how many zeros a list contains.",
      "countZeros(nums)", lambda n: n.count(0), [([0, 1, 0],), ([1, 2],), ([],), ([0, 0, 0],)])
    P("Keep positives", "Return a list with only the strictly positive numbers, in the same order.",
      "keepPositives(nums)", lambda n: [x for x in n if x > 0], [([1, -2, 3, 0],), ([-1, -2],), ([],), ([5, 6],)])
    P("Square list", "Return a list with the square of each element.",
      "squareList(nums)", lambda n: [x * x for x in n], [([1, 2, 3],), ([],), ([-2, 0, 5],), ([10],)])
    P("Count unique", "Return how many distinct values a list has.",
      "countUnique(nums)", lambda n: len(set(n)), [([1, 2, 2, 3],), ([],), ([5, 5, 5],), ([1, 2, 3],)])
    P("Longest increasing run", "Return the length of the longest run of consecutive elements that are strictly increasing. An empty list gives 0.",
      "longestIncreasingRun(nums)", lambda n: max([1 + max([0] + [k for k in range(len(n) - i) if all(n[i + t] < n[i + t + 1] for t in range(k))]) for i in range(len(n))] + [0]),
      [([1, 2, 3, 1, 2],), ([5, 4, 3],), ([],), ([1],), ([1, 3, 5, 7, 2, 4, 6, 8, 10],)])
    P("Move zeros", "Move all zeros to the end of the list while keeping the order of the other elements. Return the new list.",
      "moveZeros(nums)", lambda n: [x for x in n if x != 0] + [0] * n.count(0), [([0, 1, 0, 3, 12],), ([0, 0],), ([1, 2],), ([],), ([4, 0, 5],)])
    P("Pair with sum", "Return true if any two different elements (different positions) of the list add up to target.",
      "hasPairWithSum(nums, target)", lambda n, t: any(n[i] + n[j] == t for i in range(len(n)) for j in range(i + 1, len(n))),
      [([1, 2, 3], 5), ([1, 2, 3], 7), ([5], 10), ([5, 5], 10), ([], 0), ([-1, 1], 0)])
    P("Maximum subarray", "Return the largest sum of any non-empty contiguous sub-list.",
      "maxSubarraySum(nums)", lambda n: max(sum(n[i:j]) for i in range(len(n)) for j in range(i + 1, len(n) + 1)),
      [([-2, 1, -3, 4, -1, 2, 1, -5, 4],), ([1],), ([-3, -1, -2],), ([5, 4, -1, 7, 8],), ([2, -1, 2],)])
    P("Product except self", "Return a list where each element is the product of all the other elements of nums.",
      "productExceptSelf(nums)", lambda n: [__import__("math").prod(n[:i] + n[i + 1:]) for i in range(len(n))],
      [([1, 2, 3, 4],), ([2, 3],), ([1, 0, 3],), ([-1, 2, -3],), ([5],)])
    P("Binary search", "Given a list sorted ascending with no duplicates, return the index of target or -1 if it is not in the list.",
      "binarySearch(nums, target)", lambda n, t: n.index(t) if t in n else -1, [([1, 3, 5, 7, 9], 7), ([1, 3, 5, 7, 9], 4), ([], 1), ([2], 2), ([1, 2, 3, 4, 5, 6], 1), ([1, 2, 3, 4, 5, 6], 6)])
    P("Sort descending", "Return the list sorted from largest to smallest.",
      "sortDescending(nums)", lambda n: sorted(n, reverse=True), [([1, 3, 2],), ([],), ([5, 5, 1],), ([-1, -3, 0],)])
    P("Two smallest sum", "Return the sum of the two smallest numbers of a list with at least two elements (they are at different positions).",
      "sumOfTwoSmallest(nums)", lambda n: sum(sorted(n)[:2]), [([19, 5, 42, 2, 77],), ([1, 1],), ([-1, 5, -3],), ([10, 20, 5],)])
    P("Even index sum", "Return the sum of the elements at even positions (0, 2, 4...).",
      "evenIndexSum(nums)", lambda n: sum(n[::2]), [([1, 2, 3, 4, 5],), ([],), ([7],), ([1, 100],), ([4, 0, 4, 0],)])
    P("Count pairs", "Return how many pairs of positions i < j have nums[i] + nums[j] == target.",
      "pairsCount(nums, target)", lambda n, t: sum(1 for i in range(len(n)) for j in range(i + 1, len(n)) if n[i] + n[j] == t),
      [([1, 2, 3, 4], 5), ([1, 1, 1], 2), ([], 0), ([5], 5), ([2, 2, 3, 3], 5)])
    P("Range sum", "Return the sum of the elements from index left to index right, both inclusive.",
      "rangeSum(nums, left, right)", lambda n, l, r: sum(n[l:r + 1]), [([1, 2, 3, 4, 5], 1, 3), ([1, 2, 3], 0, 2), ([5, 6], 1, 1), ([4, 4, 4, 4], 0, 0)])
    P("Above average", "Return how many elements are strictly greater than the average of the list (non-empty).",
      "countAboveAverage(nums)", lambda n: sum(1 for x in n if x > sum(n) / len(n)), [([1, 2, 3, 4, 5],), ([5, 5, 5],), ([1],), ([1, 1, 10],), ([-1, 0, 1, 2],)])
    P("Find duplicates", "Return the values that appear more than once in the list, each listed once, sorted ascending.",
      "findDuplicates(nums)", lambda n: sorted(v for v, c in Counter(n).items() if c > 1), [([1, 2, 2, 3, 3, 3],), ([1, 2, 3],), ([],), ([4, 4, 4, 4],), ([5, 1, 5, 1, 2],)])
    P("Majority element", "Return the element that appears more than half of the time (it always exists).",
      "majorityElement(nums)", lambda n: Counter(n).most_common(1)[0][0], [([3, 2, 3],), ([2, 2, 1, 1, 1, 2, 2],), ([7],), ([1, 1, 2],), ([9, 9, 9, 8, 8],)])
    P("Collapse repeats", "Collapse consecutive equal elements into one ([1,1,2,2,1] becomes [1,2,1]).",
      "collapseRepeats(nums)", lambda n: [x for i, x in enumerate(n) if i == 0 or x != n[i - 1]], [([1, 1, 2, 2, 1],), ([],), ([3, 3, 3],), ([1, 2, 3],), ([5, 5, 6, 5, 5],)])
    P("Longest string", "Return the longest string in a non-empty list of strings. If several tie, return the first one.",
      "longestString(words)", lambda w: max(w, key=len), [(["a", "abc", "ab"],), (["hi", "yo"],), (["x"],), (["one", "three", "seven"],)])
    P("Sort by length", "Sort a list of strings by length, shortest first. Strings of equal length keep their original relative order.",
      "sortByLength(words)", lambda w: sorted(w, key=len), [(["ccc", "a", "bb"],), (["bb", "aa", "c"],), ([],), (["abc", "xyz"],)])
    P("Parity counts", "Return a dictionary {\"even\": x, \"odd\": y} with how many even and odd numbers the list has.",
      "parityCounts(nums)", lambda n: {"even": sum(1 for x in n if x % 2 == 0), "odd": sum(1 for x in n if x % 2)}, [([1, 2, 3],), ([],), ([2, 4],), ([-1, -2, 0],)])

    # ───────────────────────── MATRICES / DP ─────────────────────────
    P("Transpose matrix", "Return the transpose of a rectangular matrix (rows become columns).",
      "transposeMatrix(matrix)", lambda m: [list(r) for r in zip(*m)], [([[1, 2, 3], [4, 5, 6]],), ([[1]],), ([[1, 2], [3, 4]],), ([[1], [2], [3]],)])
    P("Diagonal sum", "Return the sum of the main diagonal of a square matrix.",
      "diagonalSum(matrix)", lambda m: sum(m[i][i] for i in range(len(m))), [([[1, 2], [3, 4]],), ([[5]],), ([[1, 0, 0], [0, 1, 0], [0, 0, 1]],), ([[2, 9, 9], [9, 3, 9], [9, 9, 4]],)])
    P("Row sums", "Return a list with the sum of each row of a matrix.",
      "rowSums(matrix)", lambda m: [sum(r) for r in m], [([[1, 2], [3, 4]],), ([[5]],), ([[1, 2, 3]],), ([[0, 0], [1, 1], [2, 2]],)])
    P("Pascal row", "Return row n (starting at 0) of Pascal's triangle as a list.",
      "pascalRow(n)", lambda n: [__import__("math").comb(n, k) for k in range(n + 1)], [(0,), (1,), (2,), (4,), (6,)])
    P("Climbing stairs", "You climb a staircase of n steps (n >= 1) taking 1 or 2 steps at a time. Return how many distinct ways you can reach the top.",
      "climbStairs(n)", lambda n: (lambda f: f(f, n))(lambda self, k: k if k <= 2 else self(self, k - 1) + self(self, k - 2)), [(1,), (2,), (3,), (5,), (10,), (15,)])

    # ───────────────────────── LÓGICA / CONDICIONALES ─────────────────────────
    P("Grade from score", "Return the letter grade: \"A\" for 90 or more, \"B\" for 80-89, \"C\" for 70-79, \"D\" for 60-69, otherwise \"F\".",
      "gradeFromScore(score)", lambda s: "A" if s >= 90 else "B" if s >= 80 else "C" if s >= 70 else "D" if s >= 60 else "F",
      [(95,), (90,), (89,), (75,), (60,), (59,), (0,)])
    P("Triangle type", "Given three side lengths return \"equilateral\", \"isosceles\" or \"scalene\". Return \"invalid\" if a side is not positive or the sides cannot form a triangle.",
      "triangleType(a, b, c)", lambda a, b, c: "invalid" if min(a, b, c) <= 0 or a + b <= c or a + c <= b or b + c <= a else "equilateral" if a == b == c else "isosceles" if a == b or b == c or a == c else "scalene",
      [(3, 3, 3), (3, 3, 4), (3, 4, 5), (1, 2, 3), (0, 1, 1), (5, 5, 8), (2, 3, 4)])
    P("Rock paper scissors", "Given the moves of two players (\"rock\", \"paper\" or \"scissors\") return \"player1\", \"player2\" or \"draw\". Rock beats scissors, scissors beats paper, paper beats rock.",
      "rockPaperScissors(p1, p2)", lambda a, b: "draw" if a == b else "player1" if (a, b) in {("rock", "scissors"), ("scissors", "paper"), ("paper", "rock")} else "player2",
      [("rock", "scissors"), ("rock", "paper"), ("paper", "paper"), ("scissors", "paper"), ("paper", "scissors"), ("scissors", "rock")])
    P("Days in month", "Return the number of days of the given month (1-12) in the given year, taking leap years into account.",
      "daysInMonth(month, year)", lambda m, y: 29 if m == 2 and (y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)) else 28 if m == 2 else 30 if m in (4, 6, 9, 11) else 31,
      [(1, 2023), (2, 2023), (2, 2024), (2, 1900), (4, 2023), (12, 2023), (2, 2000)])
    P("Season of month", "Return the season (northern hemisphere) of a month number 1-12: December-February \"winter\", March-May \"spring\", June-August \"summer\", September-November \"autumn\".",
      "seasonOfMonth(month)", lambda m: "winter" if m in (12, 1, 2) else "spring" if m in (3, 4, 5) else "summer" if m in (6, 7, 8) else "autumn",
      [(1,), (3,), (7,), (10,), (12,), (5,), (9,)])
    P("Ticket price", "Return the ticket price by age: under 5 is 0, 5-12 is 8, 13-64 is 15, and 65 or older is 10.",
      "ticketPrice(age)", lambda a: 0 if a < 5 else 8 if a <= 12 else 15 if a <= 64 else 10, [(2,), (5,), (12,), (13,), (64,), (65,), (90,)])
    P("Greeting by hour", "Given an hour 0-23 return \"morning\" (5-11), \"afternoon\" (12-17), \"evening\" (18-21) or \"night\" (22-23 and 0-4).",
      "greeting(hour)", lambda h: "morning" if 5 <= h <= 11 else "afternoon" if 12 <= h <= 17 else "evening" if 18 <= h <= 21 else "night",
      [(0,), (4,), (5,), (11,), (12,), (17,), (18,), (21,), (22,)])
    P("Divisible by", "Return the list of the numbers among 2, 3 and 5 (in that order) that divide n evenly.",
      "divisibleBy(n)", lambda n: [d for d in (2, 3, 5) if n % d == 0], [(30,), (7,), (9,), (10,), (1,), (12,)])
    P("Is between", "Return true if n is between low and high, both inclusive.",
      "isBetween(n, low, high)", lambda n, lo, hi: lo <= n <= hi, [(5, 1, 10), (1, 1, 10), (10, 1, 10), (0, 1, 10), (11, 1, 10)])
    P("Is vowel", "Return true if a single character is a vowel (a, e, i, o, u in either case).",
      "isVowel(ch)", lambda c: c.lower() in "aeiou", [("a",), ("E",), ("b",), ("Z",), ("u",)])
