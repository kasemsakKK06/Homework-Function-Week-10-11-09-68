# homework.py

import math

# 1. แปลงค่าเงินบาทเป็นเงินหยวน 
def baht_to_yuan(baht): 
   exchange = baht / 5 
   return exchange 

print(baht_to_yuan(100)) 

# 2. คำนวณพื้นที่สี่เหลี่ยมผืนผ้า 
def calculate_rectangle_area(width, height): 
    calculate = width * height 
    return calculate 

print(calculate_rectangle_area(10, 5)) 

# 3. คำนวณพื้นที่วงกลม 
def calculate_circle_area(radius): 
    area = math.pi * radius ** 2 
    return area 

print(f"{calculate_circle_area(10):.3f}") 

# 4. แปลงอุณหภูมิเซลเซียสเป็นฟาเรนไฮต์ 
def celsius_to_fahrenheit(celsius: float) -> float: 
    temperature = (celsius * 9/5) + 32 
    return temperature 

print(celsius_to_fahrenheit(30)) 

# 5. ตรวจสอบเลขคู่หรือคี่ 
def is_even(number: int) -> bool: 
   if number % 2 == 0: 
       return True 
   else: 
       return False 
   
print(is_even(10)) 
print(is_even(7)) 

# 6. หาค่ามากที่สุดระหว่างสองจำนวน 
def find_max(a: int, b: int) -> int: 
    maxest = max(a, b) 
    return maxest 

print(find_max(5, 10)) 

# 7. กลับด้านข้อความ 
def reverse_string(text: str) -> str: 
    reversed_text = text[::-1] 
    return reversed_text 

print(reverse_string("hello")) 

# 8. นับจำนวนสระในข้อความ 
def count_vowels(text: str) -> int: 
    aeiou = ["a", "e", "i", "o", "u", "A", "E", "I", "O", "U"] 
    count = 0 
    for w in text: 
        if w in aeiou: 
            count += 1 
    return count 
    
print(count_vowels("Hello world")) 

# 9. คำนวณดอกเบี้ยอย่างง่าย 
def calculate_simple_interest(principal: float, rate: float, time: int) -> float: 
    interest = (principal * rate * time) / 100 
    return interest 

print(calculate_simple_interest(1000, 5, 2)) 

# 10. ตรวจสอบ Palindrome 
def is_palindrome(text: str) -> bool: 
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]
    
print(is_palindrome("level")) 
print(is_palindrome("python"))

# 11. หาผลรวมของตัวเลขในลิสต์
def sum_list(numbers: list) -> int:
    result = sum(numbers)
    return result

print(sum_list([1, 2, 3, 4, 5]))

# 12. หาค่าเฉลี่ยของตัวเลขในลิสต์
def average_list(numbers: list) -> float:
    if not numbers:
        return 0.0
    return sum(numbers) / len(numbers)

print(average_list([10, 20, 30, 40, 50]))

# 13. คำนวณแฟกทอเรียล
def factorial(n: int) -> int:
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

print(factorial(5))

# 14. ตรวจสอบปีอธิกสุรทิน (Leap Year)
def is_leap_year(year: int) -> bool:
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False

print(is_leap_year(2024))
print(is_leap_year(2023))

# 15. ต่อข้อความสองชุด
def combine_strings(str1: str, str2: str) -> str:
    comb = str1 + str2
    return comb

print(f'"{combine_strings("Good", " Morning")}"')

# 16. คำนวณเกรด
def get_grade(score: int) -> str:
    if 80 <= score <= 100:
        return 'A'
    elif 70 <= score <= 79:
        return 'B'
    elif 60 <= score <= 69:
        return 'C'
    elif 50 <= score <= 59:
        return 'D'
    elif 0 <= score <= 49:
        return 'F'
    
print(get_grade(85))
print(get_grade(49))

# 17. หาค่าน้อยที่สุดในลิสต์
def find_min_in_list(numbers: list) -> int:
    if not numbers:
        return None
    return min(numbers) 

print(find_min_in_list([5, 3, 9, 1, 7]))

# 18. นับจำนวนตัวอักษรที่กำหนด
def count_char(text: str, char_to_find: str) -> int:
    find_text = text.count(char_to_find)
    return find_text

print(count_char("programming", "m"))

# 19. ลบข้อมูลซ้ำออกจากลิสต์
def remove_duplicates(items: list) -> list:
    my_list = sorted(list(set(items)))
    return my_list

print(remove_duplicates([1, 2, 2, 3, 4, 4, 5]))

# 20. FizzBuzz
def fizz_buzz(number: int) -> str:
    if number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    elif number % 3 == 0:
        return "Fizz"
    elif number % 5 == 0:
        return "Buzz"
    else:
        return str(number)
    
print(fizz_buzz(15))
print(fizz_buzz(6))
print(fizz_buzz(10))
print(fizz_buzz(7))