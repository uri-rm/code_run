-- GENERADO por scripts/generate_problems.py. No editar a mano.
-- Idempotente: solo inserta los retos cuyo título aún no existe.

INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Add two numbers','Given two numbers, return their sum.','Input: 2,3 Output:5','[{"input":[1,2],"output":3},{"input":[-1,5],"output":4}]','sumNums(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Add two numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Subtract two numbers','Given two numbers, return their difference.','Input: 5,3 Output:2','[{"input":[5,2],"output":3},{"input":[10,7],"output":3}]','subtractNums(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Subtract two numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Multiply two numbers','Given two numbers, return their product.','Input: 2,3 Output:6','[{"input":[2,3],"output":6},{"input":[4,5],"output":20}]','multiplyNums(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Multiply two numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Divide two numbers','Given two numbers, return their division (a divided by b).','Input: 6,2 Output:3','[{"input":[6,2],"output":3},{"input":[9,3],"output":3}]','divideNums(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Divide two numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Even or odd','Determine if a number is even or odd.','Input: 4 Output:even','[{"input":2,"output":"even"},{"input":3,"output":"odd"}]','evenOrOdd(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Even or odd');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Greater of two numbers','Return the greater of two numbers.','Input: 3,5 Output:5','[{"input":[1,2],"output":2},{"input":[10,5],"output":10}]','greaterNum(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Greater of two numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Lesser of two numbers','Return the lesser of two numbers.','Input: 3,5 Output:3','[{"input":[1,2],"output":1},{"input":[10,5],"output":5}]','lesserNum(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Lesser of two numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Positive or negative','Indicate if a number is positive, negative or zero.','Input: -1 Output:negative','[{"input":5,"output":"positive"},{"input":0,"output":"zero"}]','positiveOrNegative(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Positive or negative');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Reverse string','Reverse a string.','Input:hello Output:olleh','[{"input":"abc","output":"cba"},{"input":"python","output":"nohtyp"}]','reverseStr(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Reverse string');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'String length','Return the length of a string.','Input:hello Output:5','[{"input":"abc","output":3},{"input":"","output":0}]','strLength(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'String length');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count vowels','Count the vowels in a string.','Input:hello Output:2','[{"input":"hello","output":2},{"input":"xyz","output":0}]','countVowels(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count vowels');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count consonants','Count consonants in a string.','Input:hello Output:3','[{"input":"hello","output":3},{"input":"aeiou","output":0}]','countConsonants(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count consonants');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Palindrome','Check if a string is a palindrome.','Input:racecar Output:true','[{"input":"ana","output":true},{"input":"hello","output":false}]','isPalindrome(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Palindrome');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Factorial','Calculate the factorial of a number.','Input:5 Output:120','[{"input":3,"output":6},{"input":4,"output":24}]','factorial(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Factorial');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum of list','Sum the elements of a list.','Input:[1,2,3] Output:6','[{"input":[1,2],"output":3},{"input":[5,5],"output":10}]','sumList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum of list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Maximum in list','Return the maximum value.','Input:[1,5,3] Output:5','[{"input":[1,2,3],"output":3},{"input":[-1,-5],"output":-1}]','maxInList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Maximum in list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Minimum in list','Return the minimum value.','Input:[3,1,4] Output:1','[{"input":[5,2],"output":2},{"input":[9,7],"output":7}]','minInList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Minimum in list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Average','Return the average (arithmetic mean) of a list of numbers.','Input:[2,4] Output:3','[{"input":[2,6],"output":4},{"input":[1,1],"output":1}]','average(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Average');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count words','Count words in a string.','Input:hello world Output:2','[{"input":"hello world","output":2},{"input":"one two three","output":3}]','countWords(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count words');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Uppercase','Convert to uppercase.','Input:hello Output:HELLO','[{"input":"abc","output":"ABC"},{"input":"x","output":"X"}]','toUpperCase(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Uppercase');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Lowercase','Convert to lowercase.','Input:HELLO Output:hello','[{"input":"ABC","output":"abc"},{"input":"X","output":"x"}]','toLowerCase(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Lowercase');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'First letter','Return the first letter.','Input:hello Output:h','[{"input":"abc","output":"a"},{"input":"x","output":"x"}]','firstLetter(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'First letter');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Last letter','Return the last letter.','Input:hello Output:o','[{"input":"abc","output":"c"},{"input":"x","output":"x"}]','lastLetter(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Last letter');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Duplicate string','Duplicate a string.','Input:hi Output:hihi','[{"input":"a","output":"aa"},{"input":"ab","output":"abab"}]','duplicateStr(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Duplicate string');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Multiply list','Multiply list elements.','Input:[2,3] Output:6','[{"input":[2,3],"output":6},{"input":[4,5],"output":20}]','multiplyList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Multiply list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count occurrences','Count occurrences of a number in a list.','Input:[1,1,2],1 Output:2','[{"input":[[1,1,2],1],"output":2},{"input":[[2,3,2],2],"output":2}]','countOccurrences(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count occurrences');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Reverse list','Reverse a list.','Input:[1,2] Output:[2,1]','[{"input":[1,2,3],"output":[3,2,1]},{"input":[5],"output":[5]}]','reverseList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Reverse list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sort list','Sort list ascending.','Input:[3,1] Output:[1,3]','[{"input":[3,2,1],"output":[1,2,3]},{"input":[5,4],"output":[4,5]}]','sortList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sort list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Remove duplicates','Remove duplicate elements.','Input:[1,1,2] Output:[1,2]','[{"input":[1,1,2],"output":[1,2]},{"input":[3,3,3],"output":[3]}]','removeDuplicates(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Remove duplicates');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Prime number','Determine if a number is prime.','Input:7 Output:true','[{"input":5,"output":true},{"input":4,"output":false}]','isPrime(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Prime number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum even numbers','Sum even numbers in a list.','Input:[1,2,3] Output:2','[{"input":[2,4],"output":6},{"input":[1,3],"output":0}]','sumEvens(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum even numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count even numbers','Count even numbers in a list.','Input:[1,2,4] Output:2','[{"input":[2,4],"output":2},{"input":[1,3],"output":0}]','countEvens(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count even numbers');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Multiplication table','Return the first five multiples of a number as a list.','Input: 2 Output: [2,4,6,8,10]','[{"input":2,"output":[2,4,6,8,10]},{"input":3,"output":[3,6,9,12,15]}]','multiplicationTable(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Multiplication table');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Circle area','Calculate the area of a circle with radius r, using pi = 3.14.','Input: 2 Output: 12.56','[{"input":1,"output":3.14},{"input":2,"output":12.56}]','circleArea(r)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Circle area');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Rectangle area','Calculate rectangle area.','Input:2,3 Output:6','[{"input":[2,3],"output":6},{"input":[4,5],"output":20}]','rectangleArea(w, h)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Rectangle area');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Triangle area','Calculate triangle area.','Input:2,3 Output:3','[{"input":[2,3],"output":3},{"input":[4,6],"output":12}]','triangleArea(base, height)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Triangle area');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Celsius to Fahrenheit','Convert degrees Celsius to Fahrenheit.','Input:0 Output:32','[{"input":0,"output":32},{"input":100,"output":212}]','celsiusToFahrenheit(c)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Celsius to Fahrenheit');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Fibonacci','Return the nth Fibonacci number, where F(1) = 1 and F(2) = 1.','Input:5 Output:5','[{"input":3,"output":2},{"input":6,"output":8}]','fibonacci(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Fibonacci');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count letters','Count letters in a string.','Input:abc Output:3','[{"input":"abc","output":3},{"input":"hello","output":5}]','countLetters(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count letters');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Replace spaces','Replace spaces with hyphens.','Input:hello world Output:hello-world','[{"input":"a b","output":"a-b"},{"input":"x y z","output":"x-y-z"}]','replaceSpaces(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Replace spaces');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Remove spaces','Remove all spaces.','Input:a b Output:ab','[{"input":"a b","output":"ab"},{"input":"x y z","output":"xyz"}]','removeSpaces(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Remove spaces');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum digits','Sum the digits of a number.','Input:123 Output:6','[{"input":111,"output":3},{"input":456,"output":15}]','sumDigits(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum digits');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Reverse number','Reverse a number.','Input:123 Output:321','[{"input":12,"output":21},{"input":90,"output":9}]','reverseNumber(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Reverse number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Greatest of three','Greatest of three numbers.','Input:1,2,3 Output:3','[{"input":[1,2,3],"output":3},{"input":[9,5,7],"output":9}]','greatestOfThree(a, b, c)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Greatest of three');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Least of three','Least of three numbers.','Input:1,2,3 Output:1','[{"input":[1,2,3],"output":1},{"input":[9,5,7],"output":5}]','leastOfThree(a, b, c)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Least of three');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count characters','Count total characters.','Input:hello Output:5','[{"input":"abc","output":3},{"input":"","output":0}]','countChars(str)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count characters');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Is multiple','Check if a number is a multiple of another.','Input:6,3 Output:true','[{"input":[6,3],"output":true},{"input":[5,2],"output":false}]','isMultiple(n, divisor)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Is multiple');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Generate range','Generate a list from 1 to n.','Input:3 Output:[1,2,3]','[{"input":3,"output":[1,2,3]},{"input":1,"output":[1]}]','generateRange(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Generate range');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count negatives','Count negative numbers in a list.','Input:[-1,2,-3] Output:2','[{"input":[-1,-2],"output":2},{"input":[1,2],"output":0}]','countNegatives(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count negatives');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Cumulative sum','Return cumulative sum.','Input:[1,2,3] Output:[1,3,6]','[{"input":[1,2],"output":[1,3]},{"input":[3,3],"output":[3,6]}]','cumulativeSum(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Cumulative sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Square of a number','Return the square of a number.','Input: 3 Output: 9','[{"input":3,"output":9},{"input":0,"output":0},{"input":-4,"output":16},{"input":12,"output":144}]','square(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Square of a number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Cube of a number','Return the cube of a number.','Input: 2 Output: 8','[{"input":2,"output":8},{"input":0,"output":0},{"input":-3,"output":-27},{"input":5,"output":125}]','cube(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Cube of a number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Absolute value','Return the absolute value of a number.','Input: 5 Output: 5','[{"input":5,"output":5},{"input":-5,"output":5},{"input":0,"output":0},{"input":-120,"output":120}]','absoluteValue(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Absolute value');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Leap year','Return true if the year is a leap year (divisible by 4, except centuries, which must be divisible by 400).','Input: 2024 Output: true','[{"input":2024,"output":true},{"input":2023,"output":false},{"input":1900,"output":false},{"input":2000,"output":true},{"input":2100,"output":false}]','isLeapYear(year)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Leap year');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum from 1 to n','Return the sum of all integers from 1 to n. For n = 0 return 0.','Input: 1 Output: 1','[{"input":1,"output":1},{"input":5,"output":15},{"input":10,"output":55},{"input":100,"output":5050},{"input":0,"output":0}]','sumToN(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum from 1 to n');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum of evens up to n','Return the sum of all even numbers between 1 and n (inclusive).','Input: 1 Output: 0','[{"input":1,"output":0},{"input":2,"output":2},{"input":10,"output":30},{"input":15,"output":56},{"input":100,"output":2550}]','sumEvensUpTo(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum of evens up to n');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Greatest common divisor','Return the greatest common divisor of two positive integers.','Input: 12, 18 Output: 6','[{"input":[12,18],"output":6},{"input":[7,13],"output":1},{"input":[100,25],"output":25},{"input":[48,36],"output":12},{"input":[1,1],"output":1}]','gcd(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Greatest common divisor');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Least common multiple','Return the least common multiple of two positive integers.','Input: 4, 6 Output: 12','[{"input":[4,6],"output":12},{"input":[3,5],"output":15},{"input":[12,18],"output":36},{"input":[7,7],"output":7},{"input":[21,6],"output":42}]','lcm(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Least common multiple');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Power','Return base raised to the power exp, where exp is a non-negative integer.','Input: 2, 3 Output: 8','[{"input":[2,3],"output":8},{"input":[5,0],"output":1},{"input":[3,4],"output":81},{"input":[-2,3],"output":-8},{"input":[10,5],"output":100000}]','power(base, exp)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Power');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count digits','Return how many digits a non-negative integer has. The number 0 has 1 digit.','Input: 0 Output: 1','[{"input":0,"output":1},{"input":7,"output":1},{"input":123,"output":3},{"input":99999,"output":5},{"input":1000000,"output":7}]','countDigits(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count digits');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Perfect square','Return true if n is a perfect square (n >= 0).','Input: 16 Output: true','[{"input":16,"output":true},{"input":14,"output":false},{"input":0,"output":true},{"input":1,"output":true},{"input":99,"output":false},{"input":144,"output":true}]','isPerfectSquare(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Perfect square');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Armstrong number','An Armstrong number equals the sum of its digits each raised to the number of digits (153 = 1^3 + 5^3 + 3^3). Return true if n is one.','Input: 153 Output: true','[{"input":153,"output":true},{"input":370,"output":true},{"input":123,"output":false},{"input":9,"output":true},{"input":9474,"output":true},{"input":10,"output":false}]','isArmstrong(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Armstrong number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Perfect number','A perfect number equals the sum of its proper divisors (6 = 1 + 2 + 3). Return true if n (n >= 1) is perfect.','Input: 6 Output: true','[{"input":6,"output":true},{"input":28,"output":true},{"input":12,"output":false},{"input":1,"output":false},{"input":496,"output":true},{"input":27,"output":false}]','isPerfect(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Perfect number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Collatz steps','Starting at n (n >= 1): if even divide by 2, otherwise multiply by 3 and add 1. Return the number of steps needed to reach 1.','Input: 1 Output: 0','[{"input":1,"output":0},{"input":2,"output":1},{"input":6,"output":8},{"input":7,"output":16},{"input":27,"output":111}]','collatzSteps(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Collatz steps');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Digital root','Repeatedly sum the digits of a non-negative integer until a single digit remains, and return it.','Input: 0 Output: 0','[{"input":0,"output":0},{"input":9,"output":9},{"input":38,"output":2},{"input":493193,"output":2},{"input":16,"output":7}]','digitalRoot(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Digital root');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count primes','Return how many prime numbers are less than or equal to n.','Input: 0 Output: 0','[{"input":0,"output":0},{"input":2,"output":1},{"input":10,"output":4},{"input":30,"output":10},{"input":100,"output":25}]','countPrimes(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count primes');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum of divisors','Return the sum of all positive divisors of n (including 1 and n).','Input: 1 Output: 1','[{"input":1,"output":1},{"input":6,"output":12},{"input":12,"output":28},{"input":13,"output":14},{"input":36,"output":91}]','sumDivisors(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum of divisors');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Number of divisors','Return how many positive divisors n has.','Input: 1 Output: 1','[{"input":1,"output":1},{"input":7,"output":2},{"input":12,"output":6},{"input":36,"output":9},{"input":100,"output":9}]','countDivisors(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Number of divisors');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'To binary','Convert a non-negative integer to its binary representation as a string (no prefix). 0 becomes "0".','Input: 0 Output: "0"','[{"input":0,"output":"0"},{"input":1,"output":"1"},{"input":5,"output":"101"},{"input":10,"output":"1010"},{"input":255,"output":"11111111"}]','toBinary(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'To binary');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'From binary','Convert a binary string (e.g. "101") to its integer value.','Input: "0" Output: 0','[{"input":"0","output":0},{"input":"1","output":1},{"input":"101","output":5},{"input":"1111","output":15},{"input":"100000","output":32}]','fromBinary(bits)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'From binary');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count set bits','Return how many 1 bits a non-negative integer has in binary.','Input: 0 Output: 0','[{"input":0,"output":0},{"input":1,"output":1},{"input":7,"output":3},{"input":8,"output":1},{"input":255,"output":8}]','countSetBits(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count set bits');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Power of two','Return true if n is a power of two (1, 2, 4, 8, ...). n is a positive integer.','Input: 1 Output: true','[{"input":1,"output":true},{"input":2,"output":true},{"input":3,"output":false},{"input":16,"output":true},{"input":18,"output":false},{"input":1024,"output":true}]','isPowerOfTwo(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Power of two');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Round to nearest ten','Round a non-negative integer to the nearest multiple of ten. Halves round up (15 becomes 20).','Input: 0 Output: 0','[{"input":0,"output":0},{"input":4,"output":0},{"input":5,"output":10},{"input":14,"output":10},{"input":15,"output":20},{"input":99,"output":100}]','roundToTen(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Round to nearest ten');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Clamp','Return n limited to the range [low, high]: low if n < low, high if n > high, otherwise n.','Input: 5, 1, 10 Output: 5','[{"input":[5,1,10],"output":5},{"input":[-3,0,8],"output":0},{"input":[20,0,8],"output":8},{"input":[8,0,8],"output":8},{"input":[0,0,8],"output":0}]','clamp(n, low, high)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Clamp');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'FizzBuzz value','Return "FizzBuzz" if n is divisible by 3 and 5, "Fizz" if divisible by 3, "Buzz" if divisible by 5, otherwise n as a string.','Input: 1 Output: "1"','[{"input":1,"output":"1"},{"input":3,"output":"Fizz"},{"input":5,"output":"Buzz"},{"input":15,"output":"FizzBuzz"},{"input":14,"output":"14"},{"input":30,"output":"FizzBuzz"}]','fizzBuzz(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'FizzBuzz value');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum of squares','Return 1^2 + 2^2 + ... + n^2. For n = 0 return 0.','Input: 0 Output: 0','[{"input":0,"output":0},{"input":1,"output":1},{"input":3,"output":14},{"input":10,"output":385}]','sumOfSquares(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum of squares');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Fibonacci list','Return the first n Fibonacci numbers as a list, starting with 0 and 1. For n = 0 return an empty list.','Input: 0 Output: []','[{"input":0,"output":[]},{"input":1,"output":[0]},{"input":2,"output":[0,1]},{"input":5,"output":[0,1,1,2,3]},{"input":10,"output":[0,1,1,2,3,5,8,13,21,34]}]','fibonacciList(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Fibonacci list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Prime factors','Return the prime factors of n (n >= 2) in ascending order, repeating each factor as many times as it divides n.','Input: 2 Output: [2]','[{"input":2,"output":[2]},{"input":12,"output":[2,2,3]},{"input":13,"output":[13]},{"input":60,"output":[2,2,3,5]},{"input":97,"output":[97]},{"input":360,"output":[2,2,2,3,3,5]}]','primeFactors(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Prime factors');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Next prime','Return the smallest prime number strictly greater than n.','Input: 0 Output: 2','[{"input":0,"output":2},{"input":1,"output":2},{"input":2,"output":3},{"input":13,"output":17},{"input":20,"output":23},{"input":100,"output":101}]','nextPrime(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Next prime');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Integer square root','Return the floor of the square root of a non-negative integer.','Input: 0 Output: 0','[{"input":0,"output":0},{"input":1,"output":1},{"input":15,"output":3},{"input":16,"output":4},{"input":17,"output":4},{"input":1000,"output":31}]','intSqrt(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Integer square root');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Percentage','Return what percentage part is of total, rounded to 2 decimals (total > 0).','Input: 1, 4 Output: 25.0','[{"input":[1,4],"output":25.0},{"input":[50,200],"output":25.0},{"input":[1,3],"output":33.33},{"input":[0,5],"output":0.0},{"input":[7,7],"output":100.0}]','percentage(part, total)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Percentage');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Minimum coins','With coins of 25, 10, 5 and 1, return the minimum number of coins needed to make the given amount (a non-negative integer).','Input: 0 Output: 0','[{"input":0,"output":0},{"input":1,"output":1},{"input":30,"output":2},{"input":41,"output":4},{"input":99,"output":9},{"input":100,"output":4}]','minCoins(amount)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Minimum coins');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Format time','Convert a number of seconds (less than 100 hours) to a string in HH:MM:SS format, with each part zero-padded to 2 digits.','Input: 0 Output: "00:00:00"','[{"input":0,"output":"00:00:00"},{"input":59,"output":"00:00:59"},{"input":60,"output":"00:01:00"},{"input":3661,"output":"01:01:01"},{"input":86399,"output":"23:59:59"}]','formatTime(seconds)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Format time');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Palindrome number','Return true if a non-negative integer reads the same forwards and backwards.','Input: 121 Output: true','[{"input":121,"output":true},{"input":123,"output":false},{"input":0,"output":true},{"input":1221,"output":true},{"input":10,"output":false}]','isPalindromeNumber(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Palindrome number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Number to words','Convert an integer from 0 to 99 to English words in lowercase. Use a hyphen for compound numbers (e.g. "twenty-one").','Input: 0 Output: "zero"','[{"input":0,"output":"zero"},{"input":7,"output":"seven"},{"input":13,"output":"thirteen"},{"input":20,"output":"twenty"},{"input":21,"output":"twenty-one"},{"input":99,"output":"ninety-nine"},{"input":40,"output":"forty"}]','numberToWords(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Number to words');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Luhn check','Return true if a string of digits passes the Luhn checksum: from the right, double every second digit (subtract 9 if the result is over 9); the total must be divisible by 10.','Input: "4539578763621486" Output: true','[{"input":"4539578763621486","output":true},{"input":"1234567812345678","output":false},{"input":"79927398713","output":true},{"input":"0","output":true},{"input":"59","output":true}]','isValidLuhn(number)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Luhn check');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Capitalize words','Capitalize the first letter of every word and lowercase the rest. Words are separated by single spaces.','Input: "hello world" Output: "Hello World"','[{"input":"hello world","output":"Hello World"},{"input":"PYTHON is FUN","output":"Python Is Fun"},{"input":"a","output":"A"},{"input":"one two three","output":"One Two Three"}]','capitalizeWords(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Capitalize words');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Swap case','Swap the case of every letter: uppercase becomes lowercase and vice versa. Other characters stay the same.','Input: "Hello" Output: "hELLO"','[{"input":"Hello","output":"hELLO"},{"input":"aBc DeF 12","output":"AbC dEf 12"},{"input":"","output":""},{"input":"PYTHON","output":"python"}]','swapCase(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Swap case');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Anagram','Return true if two strings are anagrams of each other, ignoring case and spaces.','Input: "listen", "silent" Output: true','[{"input":["listen","silent"],"output":true},{"input":["Dormitory","dirty room"],"output":true},{"input":["hello","world"],"output":false},{"input":["abc","abcd"],"output":false},{"input":["",""],"output":true}]','isAnagram(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Anagram');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count a character','Count how many times a single character appears in a string (case-sensitive).','Input: "banana", "a" Output: 3','[{"input":["banana","a"],"output":3},{"input":["Hello","l"],"output":2},{"input":["Hello","h"],"output":0},{"input":["","x"],"output":0},{"input":["mississippi","s"],"output":4}]','countChar(text, ch)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count a character');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Unique characters','Remove repeated characters from a string, keeping only the first occurrence of each, in order.','Input: "aabbcc" Output: "abc"','[{"input":"aabbcc","output":"abc"},{"input":"hello","output":"helo"},{"input":"","output":""},{"input":"abcabc","output":"abc"},{"input":"mississippi","output":"misp"}]','uniqueChars(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Unique characters');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Longest word','Return the longest word in a sentence (words separated by spaces). If several tie, return the first one.','Input: "I love programming" Output: "programming"','[{"input":"I love programming","output":"programming"},{"input":"a bb cc","output":"bb"},{"input":"hi","output":"hi"},{"input":"the quick brown fox","output":"quick"}]','longestWord(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Longest word');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Clean palindrome','Return true if the text is a palindrome, considering only letters and digits and ignoring case.','Input: "A man, a plan, a canal: Panama" Output: true','[{"input":"A man, a plan, a canal: Panama","output":true},{"input":"race a car","output":false},{"input":"","output":true},{"input":"No lemon, no melon","output":true},{"input":"ab","output":false}]','isCleanPalindrome(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Clean palindrome');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Caesar cipher','Shift every letter forward by `shift` positions in the alphabet (wrapping around), preserving case. Other characters stay unchanged. shift is a non-negative integer.','Input: "abc", 1 Output: "bcd"','[{"input":["abc",1],"output":"bcd"},{"input":["xyz",3],"output":"abc"},{"input":["Hello, World!",5],"output":"Mjqqt, Btwqi!"},{"input":["abc",0],"output":"abc"},{"input":["abc",26],"output":"abc"},{"input":["Zebra",30],"output":"Difve"}]','caesarShift(text, shift)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Caesar cipher');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'First unique character','Return the first character that appears only once in the string. If there is none, return an empty string.','Input: "leetcode" Output: "l"','[{"input":"leetcode","output":"l"},{"input":"aabb","output":""},{"input":"","output":""},{"input":"abcabcd","output":"d"},{"input":"z","output":"z"}]','firstUniqueChar(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'First unique character');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Compress string','Compress a string by replacing each run of identical characters with the character followed by the run length ("aabccc" becomes "a2b1c3").','Input: "aabccc" Output: "a2b1c3"','[{"input":"aabccc","output":"a2b1c3"},{"input":"abc","output":"a1b1c1"},{"input":"","output":""},{"input":"zzzzzz","output":"z6"},{"input":"aabbaa","output":"a2b2a2"}]','compressString(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Compress string');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Reverse words','Reverse the order of the words in a sentence. Words are separated by single spaces.','Input: "hello world" Output: "world hello"','[{"input":"hello world","output":"world hello"},{"input":"one","output":"one"},{"input":"the sky is blue","output":"blue is sky the"},{"input":"a b c d","output":"d c b a"}]','reverseWords(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Reverse words');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count uppercase','Count the uppercase letters in a string.','Input: "Hello World" Output: 2','[{"input":"Hello World","output":2},{"input":"abc","output":0},{"input":"ABC","output":3},{"input":"","output":0},{"input":"aBcDe1F","output":3}]','countUppercase(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count uppercase');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Remove digits','Remove all digits from a string.','Input: "a1b2c3" Output: "abc"','[{"input":"a1b2c3","output":"abc"},{"input":"123","output":""},{"input":"abc","output":"abc"},{"input":"","output":""},{"input":"r2d2","output":"rd"}]','removeDigits(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Remove digits');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sum digits in text','Return the sum of all the digit characters found in a string (ignore other characters).','Input: "a1b2c3" Output: 6','[{"input":"a1b2c3","output":6},{"input":"abc","output":0},{"input":"999","output":27},{"input":"","output":0},{"input":"x9y9z","output":18}]','sumDigitsInText(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sum digits in text');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Longest common prefix','Return the longest common prefix of a list of words. If there is none (or the list is empty) return an empty string.','Input: ["flower","flow","flight"] Output: "fl"','[{"input":["flower","flow","flight"],"output":"fl"},{"input":["dog","racecar","car"],"output":""},{"input":["a"],"output":"a"},{"input":[],"output":""},{"input":["interview","internet","interval"],"output":"inter"}]','longestCommonPrefix(words)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Longest common prefix');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Acronym','Return the acronym of a phrase: the first letter of each word, in uppercase.','Input: "portable network graphics" Output: "PNG"','[{"input":"portable network graphics","output":"PNG"},{"input":"as soon as possible","output":"ASAP"},{"input":"hello","output":"H"},{"input":"Frequently asked questions","output":"FAQ"}]','acronym(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Acronym');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Pangram','Return true if the text contains every letter of the English alphabet at least once (ignoring case).','Input: "The quick brown fox jumps over the lazy dog" Output: true','[{"input":"The quick brown fox jumps over the lazy dog","output":true},{"input":"Hello world","output":false},{"input":"","output":false},{"input":"Pack my box with five dozen liquor jugs","output":true}]','isPangram(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Pangram');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count substring','Count how many non-overlapping times `sub` appears in `text`.','Input: "abababab", "ab" Output: 4','[{"input":["abababab","ab"],"output":4},{"input":["aaaa","aa"],"output":2},{"input":["hello","z"],"output":0},{"input":["banana","an"],"output":2},{"input":["","a"],"output":0}]','countSubstring(text, sub)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count substring');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Repeat string','Return the text repeated n times (n >= 0).','Input: "ab", 3 Output: "ababab"','[{"input":["ab",3],"output":"ababab"},{"input":["x",0],"output":""},{"input":["",5],"output":""},{"input":["hi ",2],"output":"hi hi "}]','repeatString(text, n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Repeat string');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Snake to camel','Convert a snake_case string to camelCase ("hello_big_world" becomes "helloBigWorld").','Input: "hello_world" Output: "helloWorld"','[{"input":"hello_world","output":"helloWorld"},{"input":"one","output":"one"},{"input":"make_it_so_now","output":"makeItSoNow"},{"input":"a_b_c","output":"aBC"}]','snakeToCamel(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Snake to camel');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Camel to snake','Convert a camelCase string to snake_case ("helloBigWorld" becomes "hello_big_world").','Input: "helloWorld" Output: "hello_world"','[{"input":"helloWorld","output":"hello_world"},{"input":"one","output":"one"},{"input":"makeItSoNow","output":"make_it_so_now"},{"input":"aBC","output":"a_b_c"}]','camelToSnake(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Camel to snake');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Remove vowels','Remove all vowels (a, e, i, o, u in either case) from a string.','Input: "hello" Output: "hll"','[{"input":"hello","output":"hll"},{"input":"AEIOU","output":""},{"input":"rhythm","output":"rhythm"},{"input":"Programming Language","output":"Prgrmmng Lngg"},{"input":"","output":""}]','removeVowels(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Remove vowels');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Most frequent character','Return the character that appears most often in a non-empty string. On a tie, return the one that comes first alphabetically (by character code).','Input: "hello" Output: "l"','[{"input":"hello","output":"l"},{"input":"abcabc","output":"a"},{"input":"zzzy","output":"z"},{"input":"a","output":"a"},{"input":"aabbbcc","output":"b"}]','mostFrequentChar(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Most frequent character');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'String rotation','Return true if string b is a rotation of string a (e.g. "cdeab" is a rotation of "abcde").','Input: "abcde", "cdeab" Output: true','[{"input":["abcde","cdeab"],"output":true},{"input":["abcde","abced"],"output":false},{"input":["a","a"],"output":true},{"input":["ab","abc"],"output":false},{"input":["waterbottle","erbottlewat"],"output":true}]','isRotation(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'String rotation');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Middle character','Return the middle character of a non-empty string, or the two middle characters if its length is even.','Input: "abc" Output: "b"','[{"input":"abc","output":"b"},{"input":"abcd","output":"bc"},{"input":"a","output":"a"},{"input":"ab","output":"ab"},{"input":"testing","output":"t"}]','middleChar(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Middle character');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Mask string','Replace every character with "#" except the last four. If the string has four or fewer characters, return it unchanged.','Input: "4556737586899855" Output: "############9855"','[{"input":"4556737586899855","output":"############9855"},{"input":"abcd","output":"abcd"},{"input":"abcde","output":"#bcde"},{"input":"12","output":"12"},{"input":"","output":""}]','maskString(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Mask string');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Normalize spaces','Trim spaces from both ends of the text and collapse any run of spaces in the middle into a single space.','Input: "  hello   world  " Output: "hello world"','[{"input":"  hello   world  ","output":"hello world"},{"input":"a b","output":"a b"},{"input":"   ","output":""},{"input":"one  two   three","output":"one two three"}]','normalizeSpaces(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Normalize spaces');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Letter frequency','Return a dictionary with the count of each letter (a-z, case-insensitive, lowercase keys). Ignore every non-letter character.','Input: "Hello" Output: {"e":1,"h":1,"l":2,"o":1}','[{"input":"Hello","output":{"e":1,"h":1,"l":2,"o":1}},{"input":"aAbB!","output":{"a":2,"b":2}},{"input":"123","output":{}},{"input":"","output":{}},{"input":"Mississippi","output":{"i":4,"m":1,"p":2,"s":4}}]','letterFrequency(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Letter frequency');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Valid parentheses','Given a string containing only ()[]{} characters, return true if every bracket is closed by the same type in the correct order.','Input: "()" Output: true','[{"input":"()","output":true},{"input":"()[]{}","output":true},{"input":"(]","output":false},{"input":"([)]","output":false},{"input":"{[]}","output":true},{"input":"","output":true},{"input":"(((","output":false}]','validParentheses(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Valid parentheses');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Parentheses depth','Given a string of balanced parentheses, return the maximum nesting depth. For an empty string return 0.','Input: "(())" Output: 2','[{"input":"(())","output":2},{"input":"()()","output":1},{"input":"","output":0},{"input":"((()))()","output":3},{"input":"()(())","output":2}]','maxDepth(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Parentheses depth');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Roman to integer','Convert a Roman numeral (I, V, X, L, C, D, M with subtractive notation such as IV or IX) to an integer.','Input: "III" Output: 3','[{"input":"III","output":3},{"input":"IV","output":4},{"input":"IX","output":9},{"input":"LVIII","output":58},{"input":"MCMXCIV","output":1994},{"input":"MMXXIV","output":2024}]','romanToInt(s)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Roman to integer');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Integer to Roman','Convert an integer between 1 and 3999 to a Roman numeral.','Input: 3 Output: "III"','[{"input":3,"output":"III"},{"input":4,"output":"IV"},{"input":9,"output":"IX"},{"input":58,"output":"LVIII"},{"input":1994,"output":"MCMXCIV"},{"input":3999,"output":"MMMCMXCIX"}]','intToRoman(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Integer to Roman');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Add binary strings','Given two binary strings, return their sum as a binary string.','Input: "11", "1" Output: "100"','[{"input":["11","1"],"output":"100"},{"input":["1010","1011"],"output":"10101"},{"input":["0","0"],"output":"0"},{"input":["111","111"],"output":"1110"},{"input":["1","1"],"output":"10"}]','addBinary(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Add binary strings');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Longest unique substring','Return the length of the longest substring that contains no repeated characters.','Input: "abcabcbb" Output: 3','[{"input":"abcabcbb","output":3},{"input":"bbbbb","output":1},{"input":"pwwkew","output":3},{"input":"","output":0},{"input":"abcdef","output":6}]','lengthOfLongestSubstring(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Longest unique substring');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Subsequence','Return true if `s` is a subsequence of `t` (its characters appear in t in the same order, not necessarily adjacent).','Input: "abc", "ahbgdc" Output: true','[{"input":["abc","ahbgdc"],"output":true},{"input":["axc","ahbgdc"],"output":false},{"input":["","abc"],"output":true},{"input":["abc",""],"output":false},{"input":["ace","abcde"],"output":true}]','isSubsequence(s, t)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Subsequence');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Unique words','Count how many distinct words a sentence has, ignoring case. Words are separated by spaces and have no punctuation.','Input: "the cat and The dog" Output: 4','[{"input":"the cat and The dog","output":4},{"input":"a a a","output":1},{"input":"one","output":1},{"input":"Hello hello HELLO world","output":2}]','countUniqueWords(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Unique words');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Word frequency','Return a dictionary with how many times each word appears. Ignore case (use lowercase keys); words are separated by whitespace and have no punctuation.','Input: "the cat and the hat" Output: {"the":2,"cat":1,"and":1,"hat":1}','[{"input":"the cat and the hat","output":{"the":2,"cat":1,"and":1,"hat":1}},{"input":"a A a","output":{"a":3}},{"input":"one","output":{"one":1}},{"input":"to be or not to be","output":{"to":2,"be":2,"or":1,"not":1}}]','wordFrequency(text)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Word frequency');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Second largest','Return the second largest distinct value in a list (it always has at least two distinct values).','Input: [1,2,3] Output: 2','[{"input":[1,2,3],"output":2},{"input":[5,5,4],"output":4},{"input":[-1,-5,-3],"output":-3},{"input":[10,9],"output":9},{"input":[2,8,8,7,1],"output":7}]','secondLargest(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Second largest');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Second smallest','Return the second smallest distinct value in a list (it always has at least two distinct values).','Input: [1,2,3] Output: 2','[{"input":[1,2,3],"output":2},{"input":[5,5,4],"output":5},{"input":[-1,-5,-3],"output":-3},{"input":[10,9],"output":10},{"input":[2,2,8,1,1],"output":2}]','secondSmallest(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Second smallest');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'List contains','Return true if the list contains the target value.','Input: [1,2,3], 2 Output: true','[{"input":[[1,2,3],2],"output":true},{"input":[[1,2,3],5],"output":false},{"input":[[],1],"output":false},{"input":[[0],0],"output":true}]','containsValue(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'List contains');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Index of value','Return the index of the first occurrence of target in the list, or -1 if it is not present.','Input: [5,3,7], 7 Output: 2','[{"input":[[5,3,7],7],"output":2},{"input":[[5,3,7],1],"output":-1},{"input":[[],1],"output":-1},{"input":[[2,2,2],2],"output":0},{"input":[[1,4,4],4],"output":1}]','indexOfValue(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Index of value');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Flatten list','Given a list of lists, return a single flat list with all the elements in order.','Input: [[1,2],[3]] Output: [1,2,3]','[{"input":[[1,2],[3]],"output":[1,2,3]},{"input":[],"output":[]},{"input":[[],[1]],"output":[1]},{"input":[[1],[2],[3,4]],"output":[1,2,3,4]}]','flattenList(nested)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Flatten list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Merge sorted lists','Merge two lists that are already sorted ascending into one sorted list.','Input: [1,3,5], [2,4,6] Output: [1,2,3,4,5,6]','[{"input":[[1,3,5],[2,4,6]],"output":[1,2,3,4,5,6]},{"input":[[],[1]],"output":[1]},{"input":[[1,1],[1,2]],"output":[1,1,1,2]},{"input":[[5],[]],"output":[5]},{"input":[[1,2,3],[7,8]],"output":[1,2,3,7,8]}]','mergeSorted(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Merge sorted lists');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Rotate right','Rotate a list to the right by k positions (k >= 0, it may be larger than the list length). Return the rotated list.','Input: [1,2,3,4,5], 2 Output: [4,5,1,2,3]','[{"input":[[1,2,3,4,5],2],"output":[4,5,1,2,3]},{"input":[[1,2,3],0],"output":[1,2,3]},{"input":[[1,2,3],3],"output":[1,2,3]},{"input":[[1,2,3],4],"output":[3,1,2]},{"input":[[],5],"output":[]},{"input":[[7],10],"output":[7]}]','rotateRight(nums, k)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Rotate right');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Missing number','A list holds n distinct numbers taken from 0..n. Return the one number from that range that is missing.','Input: [3,0,1] Output: 2','[{"input":[3,0,1],"output":2},{"input":[0,1],"output":2},{"input":[1],"output":0},{"input":[9,6,4,2,3,5,7,0,1],"output":8},{"input":[0],"output":1}]','missingNumber(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Missing number');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Two sum','Return the indices [i, j] (with i < j) of the two numbers that add up to target. There is exactly one valid pair.','Input: [2,7,11,15], 9 Output: [0,1]','[{"input":[[2,7,11,15],9],"output":[0,1]},{"input":[[3,2,4],6],"output":[1,2]},{"input":[[3,3],6],"output":[0,1]},{"input":[[1,5,3,8],11],"output":[2,3]},{"input":[[-1,-2,-3,-4,-5],-8],"output":[2,4]}]','twoSum(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Two sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Is sorted','Return true if the list is sorted in non-decreasing order.','Input: [1,2,3] Output: true','[{"input":[1,2,3],"output":true},{"input":[1,1,2],"output":true},{"input":[3,2,1],"output":false},{"input":[],"output":true},{"input":[5],"output":true},{"input":[1,3,2],"output":false}]','isSorted(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Is sorted');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Median','Return the median of a non-empty list of numbers. For an even length, return the average of the two middle values.','Input: [3,1,2] Output: 2','[{"input":[3,1,2],"output":2},{"input":[4,1,3,2],"output":2.5},{"input":[5],"output":5},{"input":[1,2],"output":1.5},{"input":[7,1,9,3,5],"output":5}]','median(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Median');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Mode','Return the value that appears most often in a non-empty list. On a tie, return the smallest of the tied values.','Input: [1,2,2,3] Output: 2','[{"input":[1,2,2,3],"output":2},{"input":[1,1,2,2],"output":1},{"input":[5],"output":5},{"input":[4,4,4,1,1],"output":4},{"input":[-1,-1,0],"output":-1}]','modeValue(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Mode');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'First n elements','Return a list with the first n elements of nums (or all of them if it has fewer than n).','Input: [1,2,3,4], 2 Output: [1,2]','[{"input":[[1,2,3,4],2],"output":[1,2]},{"input":[[1,2],5],"output":[1,2]},{"input":[[1,2,3],0],"output":[]},{"input":[[],3],"output":[]}]','firstN(nums, n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'First n elements');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Remove value','Return a new list with every occurrence of value removed, keeping the order of the rest.','Input: [1,2,3,2], 2 Output: [1,3]','[{"input":[[1,2,3,2],2],"output":[1,3]},{"input":[[1,1],1],"output":[]},{"input":[[1,2],5],"output":[1,2]},{"input":[[],1],"output":[]}]','removeValue(nums, value)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Remove value');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Interleave lists','Combine two lists by alternating their elements (a1, b1, a2, b2...). When one list runs out, append the remainder of the other.','Input: [1,3,5], [2,4,6] Output: [1,2,3,4,5,6]','[{"input":[[1,3,5],[2,4,6]],"output":[1,2,3,4,5,6]},{"input":[[1,2,3],[9]],"output":[1,9,2,3]},{"input":[[],[1,2]],"output":[1,2]},{"input":[[1],[]],"output":[1]}]','interleave(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Interleave lists');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Chunk list','Split a list into consecutive chunks of the given size (the last chunk may be smaller). size >= 1.','Input: [1,2,3,4,5], 2 Output: [[1,2],[3,4],[5]]','[{"input":[[1,2,3,4,5],2],"output":[[1,2],[3,4],[5]]},{"input":[[1,2,3],3],"output":[[1,2,3]]},{"input":[[],2],"output":[]},{"input":[[1,2,3],5],"output":[[1,2,3]]},{"input":[[1,2,3,4],1],"output":[[1],[2],[3],[4]]}]','chunkList(nums, size)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Chunk list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'List intersection','Return the distinct values that appear in both lists, sorted ascending.','Input: [1,2,2,3], [2,3,4] Output: [2,3]','[{"input":[[1,2,2,3],[2,3,4]],"output":[2,3]},{"input":[[1],[2]],"output":[]},{"input":[[],[1]],"output":[]},{"input":[[5,5],[5,5,5]],"output":[5]},{"input":[[4,3,2],[2,4]],"output":[2,4]}]','intersection(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'List intersection');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'List difference','Return the elements of a that are not in b, keeping their order and duplicates.','Input: [1,2,3,2], [2] Output: [1,3]','[{"input":[[1,2,3,2],[2]],"output":[1,3]},{"input":[[1,2],[]],"output":[1,2]},{"input":[[1,2],[1,2]],"output":[]},{"input":[[],[1]],"output":[]},{"input":[[5,6,5],[6]],"output":[5,5]}]','listDifference(a, b)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'List difference');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Max minus min','Return the difference between the largest and the smallest value of a non-empty list.','Input: [1,5,3] Output: 4','[{"input":[1,5,3],"output":4},{"input":[7],"output":0},{"input":[-5,5],"output":10},{"input":[2,2,2],"output":0},{"input":[10,1,4,9],"output":9}]','maxMinDiff(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Max minus min');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count zeros','Count how many zeros a list contains.','Input: [0,1,0] Output: 2','[{"input":[0,1,0],"output":2},{"input":[1,2],"output":0},{"input":[],"output":0},{"input":[0,0,0],"output":3}]','countZeros(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count zeros');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Keep positives','Return a list with only the strictly positive numbers, in the same order.','Input: [1,-2,3,0] Output: [1,3]','[{"input":[1,-2,3,0],"output":[1,3]},{"input":[-1,-2],"output":[]},{"input":[],"output":[]},{"input":[5,6],"output":[5,6]}]','keepPositives(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Keep positives');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Square list','Return a list with the square of each element.','Input: [1,2,3] Output: [1,4,9]','[{"input":[1,2,3],"output":[1,4,9]},{"input":[],"output":[]},{"input":[-2,0,5],"output":[4,0,25]},{"input":[10],"output":[100]}]','squareList(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Square list');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count unique','Return how many distinct values a list has.','Input: [1,2,2,3] Output: 3','[{"input":[1,2,2,3],"output":3},{"input":[],"output":0},{"input":[5,5,5],"output":1},{"input":[1,2,3],"output":3}]','countUnique(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count unique');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Longest increasing run','Return the length of the longest run of consecutive elements that are strictly increasing. An empty list gives 0.','Input: [1,2,3,1,2] Output: 3','[{"input":[1,2,3,1,2],"output":3},{"input":[5,4,3],"output":1},{"input":[],"output":0},{"input":[1],"output":1},{"input":[1,3,5,7,2,4,6,8,10],"output":5}]','longestIncreasingRun(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Longest increasing run');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Move zeros','Move all zeros to the end of the list while keeping the order of the other elements. Return the new list.','Input: [0,1,0,3,12] Output: [1,3,12,0,0]','[{"input":[0,1,0,3,12],"output":[1,3,12,0,0]},{"input":[0,0],"output":[0,0]},{"input":[1,2],"output":[1,2]},{"input":[],"output":[]},{"input":[4,0,5],"output":[4,5,0]}]','moveZeros(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Move zeros');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Pair with sum','Return true if any two different elements (different positions) of the list add up to target.','Input: [1,2,3], 5 Output: true','[{"input":[[1,2,3],5],"output":true},{"input":[[1,2,3],7],"output":false},{"input":[[5],10],"output":false},{"input":[[5,5],10],"output":true},{"input":[[],0],"output":false},{"input":[[-1,1],0],"output":true}]','hasPairWithSum(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Pair with sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Maximum subarray','Return the largest sum of any non-empty contiguous sub-list.','Input: [-2,1,-3,4,-1,2,1,-5,4] Output: 6','[{"input":[-2,1,-3,4,-1,2,1,-5,4],"output":6},{"input":[1],"output":1},{"input":[-3,-1,-2],"output":-1},{"input":[5,4,-1,7,8],"output":23},{"input":[2,-1,2],"output":3}]','maxSubarraySum(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Maximum subarray');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Product except self','Return a list where each element is the product of all the other elements of nums.','Input: [1,2,3,4] Output: [24,12,8,6]','[{"input":[1,2,3,4],"output":[24,12,8,6]},{"input":[2,3],"output":[3,2]},{"input":[1,0,3],"output":[0,3,0]},{"input":[-1,2,-3],"output":[-6,3,-2]},{"input":[5],"output":[1]}]','productExceptSelf(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Product except self');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Binary search','Given a list sorted ascending with no duplicates, return the index of target or -1 if it is not in the list.','Input: [1,3,5,7,9], 7 Output: 3','[{"input":[[1,3,5,7,9],7],"output":3},{"input":[[1,3,5,7,9],4],"output":-1},{"input":[[],1],"output":-1},{"input":[[2],2],"output":0},{"input":[[1,2,3,4,5,6],1],"output":0},{"input":[[1,2,3,4,5,6],6],"output":5}]','binarySearch(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Binary search');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sort descending','Return the list sorted from largest to smallest.','Input: [1,3,2] Output: [3,2,1]','[{"input":[1,3,2],"output":[3,2,1]},{"input":[],"output":[]},{"input":[5,5,1],"output":[5,5,1]},{"input":[-1,-3,0],"output":[0,-1,-3]}]','sortDescending(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sort descending');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Two smallest sum','Return the sum of the two smallest numbers of a list with at least two elements (they are at different positions).','Input: [19,5,42,2,77] Output: 7','[{"input":[19,5,42,2,77],"output":7},{"input":[1,1],"output":2},{"input":[-1,5,-3],"output":-4},{"input":[10,20,5],"output":15}]','sumOfTwoSmallest(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Two smallest sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Even index sum','Return the sum of the elements at even positions (0, 2, 4...).','Input: [1,2,3,4,5] Output: 9','[{"input":[1,2,3,4,5],"output":9},{"input":[],"output":0},{"input":[7],"output":7},{"input":[1,100],"output":1},{"input":[4,0,4,0],"output":8}]','evenIndexSum(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Even index sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Count pairs','Return how many pairs of positions i < j have nums[i] + nums[j] == target.','Input: [1,2,3,4], 5 Output: 2','[{"input":[[1,2,3,4],5],"output":2},{"input":[[1,1,1],2],"output":3},{"input":[[],0],"output":0},{"input":[[5],5],"output":0},{"input":[[2,2,3,3],5],"output":4}]','pairsCount(nums, target)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Count pairs');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Range sum','Return the sum of the elements from index left to index right, both inclusive.','Input: [1,2,3,4,5], 1, 3 Output: 9','[{"input":[[1,2,3,4,5],1,3],"output":9},{"input":[[1,2,3],0,2],"output":6},{"input":[[5,6],1,1],"output":6},{"input":[[4,4,4,4],0,0],"output":4}]','rangeSum(nums, left, right)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Range sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Above average','Return how many elements are strictly greater than the average of the list (non-empty).','Input: [1,2,3,4,5] Output: 2','[{"input":[1,2,3,4,5],"output":2},{"input":[5,5,5],"output":0},{"input":[1],"output":0},{"input":[1,1,10],"output":1},{"input":[-1,0,1,2],"output":2}]','countAboveAverage(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Above average');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Find duplicates','Return the values that appear more than once in the list, each listed once, sorted ascending.','Input: [1,2,2,3,3,3] Output: [2,3]','[{"input":[1,2,2,3,3,3],"output":[2,3]},{"input":[1,2,3],"output":[]},{"input":[],"output":[]},{"input":[4,4,4,4],"output":[4]},{"input":[5,1,5,1,2],"output":[1,5]}]','findDuplicates(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Find duplicates');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Majority element','Return the element that appears more than half of the time (it always exists).','Input: [3,2,3] Output: 3','[{"input":[3,2,3],"output":3},{"input":[2,2,1,1,1,2,2],"output":2},{"input":[7],"output":7},{"input":[1,1,2],"output":1},{"input":[9,9,9,8,8],"output":9}]','majorityElement(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Majority element');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Collapse repeats','Collapse consecutive equal elements into one ([1,1,2,2,1] becomes [1,2,1]).','Input: [1,1,2,2,1] Output: [1,2,1]','[{"input":[1,1,2,2,1],"output":[1,2,1]},{"input":[],"output":[]},{"input":[3,3,3],"output":[3]},{"input":[1,2,3],"output":[1,2,3]},{"input":[5,5,6,5,5],"output":[5,6,5]}]','collapseRepeats(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Collapse repeats');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Longest string','Return the longest string in a non-empty list of strings. If several tie, return the first one.','Input: ["a","abc","ab"] Output: "abc"','[{"input":["a","abc","ab"],"output":"abc"},{"input":["hi","yo"],"output":"hi"},{"input":["x"],"output":"x"},{"input":["one","three","seven"],"output":"three"}]','longestString(words)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Longest string');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Sort by length','Sort a list of strings by length, shortest first. Strings of equal length keep their original relative order.','Input: ["ccc","a","bb"] Output: ["a","bb","ccc"]','[{"input":["ccc","a","bb"],"output":["a","bb","ccc"]},{"input":["bb","aa","c"],"output":["c","bb","aa"]},{"input":[],"output":[]},{"input":["abc","xyz"],"output":["abc","xyz"]}]','sortByLength(words)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Sort by length');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Parity counts','Return a dictionary {"even": x, "odd": y} with how many even and odd numbers the list has.','Input: [1,2,3] Output: {"even":1,"odd":2}','[{"input":[1,2,3],"output":{"even":1,"odd":2}},{"input":[],"output":{"even":0,"odd":0}},{"input":[2,4],"output":{"even":2,"odd":0}},{"input":[-1,-2,0],"output":{"even":2,"odd":1}}]','parityCounts(nums)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Parity counts');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Transpose matrix','Return the transpose of a rectangular matrix (rows become columns).','Input: [[1,2,3],[4,5,6]] Output: [[1,4],[2,5],[3,6]]','[{"input":[[1,2,3],[4,5,6]],"output":[[1,4],[2,5],[3,6]]},{"input":[[1]],"output":[[1]]},{"input":[[1,2],[3,4]],"output":[[1,3],[2,4]]},{"input":[[1],[2],[3]],"output":[[1,2,3]]}]','transposeMatrix(matrix)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Transpose matrix');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Diagonal sum','Return the sum of the main diagonal of a square matrix.','Input: [[1,2],[3,4]] Output: 5','[{"input":[[1,2],[3,4]],"output":5},{"input":[[5]],"output":5},{"input":[[1,0,0],[0,1,0],[0,0,1]],"output":3},{"input":[[2,9,9],[9,3,9],[9,9,4]],"output":9}]','diagonalSum(matrix)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Diagonal sum');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Row sums','Return a list with the sum of each row of a matrix.','Input: [[1,2],[3,4]] Output: [3,7]','[{"input":[[1,2],[3,4]],"output":[3,7]},{"input":[[5]],"output":[5]},{"input":[[1,2,3]],"output":[6]},{"input":[[0,0],[1,1],[2,2]],"output":[0,2,4]}]','rowSums(matrix)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Row sums');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Pascal row','Return row n (starting at 0) of Pascal''s triangle as a list.','Input: 0 Output: [1]','[{"input":0,"output":[1]},{"input":1,"output":[1,1]},{"input":2,"output":[1,2,1]},{"input":4,"output":[1,4,6,4,1]},{"input":6,"output":[1,6,15,20,15,6,1]}]','pascalRow(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Pascal row');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Climbing stairs','You climb a staircase of n steps (n >= 1) taking 1 or 2 steps at a time. Return how many distinct ways you can reach the top.','Input: 1 Output: 1','[{"input":1,"output":1},{"input":2,"output":2},{"input":3,"output":3},{"input":5,"output":8},{"input":10,"output":89},{"input":15,"output":987}]','climbStairs(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Climbing stairs');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Grade from score','Return the letter grade: "A" for 90 or more, "B" for 80-89, "C" for 70-79, "D" for 60-69, otherwise "F".','Input: 95 Output: "A"','[{"input":95,"output":"A"},{"input":90,"output":"A"},{"input":89,"output":"B"},{"input":75,"output":"C"},{"input":60,"output":"D"},{"input":59,"output":"F"},{"input":0,"output":"F"}]','gradeFromScore(score)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Grade from score');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Triangle type','Given three side lengths return "equilateral", "isosceles" or "scalene". Return "invalid" if a side is not positive or the sides cannot form a triangle.','Input: 3, 3, 3 Output: "equilateral"','[{"input":[3,3,3],"output":"equilateral"},{"input":[3,3,4],"output":"isosceles"},{"input":[3,4,5],"output":"scalene"},{"input":[1,2,3],"output":"invalid"},{"input":[0,1,1],"output":"invalid"},{"input":[5,5,8],"output":"isosceles"},{"input":[2,3,4],"output":"scalene"}]','triangleType(a, b, c)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Triangle type');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Rock paper scissors','Given the moves of two players ("rock", "paper" or "scissors") return "player1", "player2" or "draw". Rock beats scissors, scissors beats paper, paper beats rock.','Input: "rock", "scissors" Output: "player1"','[{"input":["rock","scissors"],"output":"player1"},{"input":["rock","paper"],"output":"player2"},{"input":["paper","paper"],"output":"draw"},{"input":["scissors","paper"],"output":"player1"},{"input":["paper","scissors"],"output":"player2"},{"input":["scissors","rock"],"output":"player2"}]','rockPaperScissors(p1, p2)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Rock paper scissors');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Days in month','Return the number of days of the given month (1-12) in the given year, taking leap years into account.','Input: 1, 2023 Output: 31','[{"input":[1,2023],"output":31},{"input":[2,2023],"output":28},{"input":[2,2024],"output":29},{"input":[2,1900],"output":28},{"input":[4,2023],"output":30},{"input":[12,2023],"output":31},{"input":[2,2000],"output":29}]','daysInMonth(month, year)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Days in month');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Season of month','Return the season (northern hemisphere) of a month number 1-12: December-February "winter", March-May "spring", June-August "summer", September-November "autumn".','Input: 1 Output: "winter"','[{"input":1,"output":"winter"},{"input":3,"output":"spring"},{"input":7,"output":"summer"},{"input":10,"output":"autumn"},{"input":12,"output":"winter"},{"input":5,"output":"spring"},{"input":9,"output":"autumn"}]','seasonOfMonth(month)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Season of month');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Ticket price','Return the ticket price by age: under 5 is 0, 5-12 is 8, 13-64 is 15, and 65 or older is 10.','Input: 2 Output: 0','[{"input":2,"output":0},{"input":5,"output":8},{"input":12,"output":8},{"input":13,"output":15},{"input":64,"output":15},{"input":65,"output":10},{"input":90,"output":10}]','ticketPrice(age)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Ticket price');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Greeting by hour','Given an hour 0-23 return "morning" (5-11), "afternoon" (12-17), "evening" (18-21) or "night" (22-23 and 0-4).','Input: 0 Output: "night"','[{"input":0,"output":"night"},{"input":4,"output":"night"},{"input":5,"output":"morning"},{"input":11,"output":"morning"},{"input":12,"output":"afternoon"},{"input":17,"output":"afternoon"},{"input":18,"output":"evening"},{"input":21,"output":"evening"},{"input":22,"output":"night"}]','greeting(hour)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Greeting by hour');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Divisible by','Return the list of the numbers among 2, 3 and 5 (in that order) that divide n evenly.','Input: 30 Output: [2,3,5]','[{"input":30,"output":[2,3,5]},{"input":7,"output":[]},{"input":9,"output":[3]},{"input":10,"output":[2,5]},{"input":1,"output":[]},{"input":12,"output":[2,3]}]','divisibleBy(n)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Divisible by');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Is between','Return true if n is between low and high, both inclusive.','Input: 5, 1, 10 Output: true','[{"input":[5,1,10],"output":true},{"input":[1,1,10],"output":true},{"input":[10,1,10],"output":true},{"input":[0,1,10],"output":false},{"input":[11,1,10],"output":false}]','isBetween(n, low, high)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Is between');
INSERT INTO problem (title, description, examples, test_cases, `function`)
SELECT 'Is vowel','Return true if a single character is a vowel (a, e, i, o, u in either case).','Input: "a" Output: true','[{"input":"a","output":true},{"input":"E","output":true},{"input":"b","output":false},{"input":"Z","output":false},{"input":"u","output":true}]','isVowel(ch)' FROM DUAL
WHERE NOT EXISTS (SELECT 1 FROM problem WHERE title = 'Is vowel');
