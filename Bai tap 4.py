#1.Write a Python function to find the maximum of three numbers.
def max_of_number(*args: float) -> float:
    m = args[0]
    for x in args:
        if x > m:
            m = x
    return m
#2.Write a Python function to sum all the numbers in a list
def sum_of_number(*args: float) -> float:
    m = 0
    for i in args:
        m +=i
    return m
#3.Write a Python program to reverse a string.
def reversed_string(s: str) -> str:
    reverse_string = ""
    for i in s:
        reverse_string = i + reverse_string
    return reverse_string
#4.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n: int):
    if n<0:
        return None
    result = 1
    for i in range(1, n+1):
        result *= i
    return result
#5.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n/2)):
        if n % i == 0:
            return False
    return True
#6.Write a Python function to print
      #6.1.all prime numbers that less than a number (enter prompt keyboard).
def less_than_number(n):
    result = []
    for i in range(2,n):   #In ra các số nguyên số nhỏ hơn n
        if is_prime(i):
            result.append(i)
    return result

      #6.2.the first N prime numbers
def first_n_prime(n: int) -> list:
    result = []
    num=2
    while len(result) < n:
        if is_prime(num):
            result.append(num)
        num += 1
    return result
#7.Write a Python function to check whether a number is "Perfect" or not. Then print all perfect number that less than 1000.
def is_perfect(n: int) -> bool:
    if n < 2:
        return False
    divisor_sum = 0
    for i in range(1, n):
        if n % i == 0:
            divisor_sum += i
    return divisor_sum==n
def perfect_number_less_than(limit: int) -> list:
    result = []
    for i in range(2, limit):
        if is_perfect(i):
            result.append(i)
    return result
#8.Write a Python function to check whether a string is a pangram or not.
def is_pangram(s):
    s = s.lower()
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    for letter in alphabet:
        if letter not in s:
            return False
        return True







if __name__ == '__main__':
#print(max_of_number(6,7,10))
#print(sum_of_number(4,6,7))
#print(reversed_string("Hello python"))
#print("5! =", factorial(5))
#print("11 có phai là so nguyen to khong? -> ", is_prime(11))
#print("Cac so nguyen to nho hon 20 la:",less_than_number(20))
#print("N so nguyen to dau tien:", first_n_prime(10))
#print(f'So 6 co phai la so "Perfect" khong? -> {is_perfect(6)}')
#print(f'Cac so "Perfect" nho hon 1000 la: {perfect_number_less_than(1000)}')
 print(f'Chuoi "The quick brown fox jumps over the lazy dog" co phai chuoi Pangram khong? -> {is_pangram("The quick brown fox jumps over the lazy dog")}')
 print(f'Chuoi"Hello python" co phai chuoi Pangram khong? -> {is_pangram("Hello python")}')