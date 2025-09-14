# s68114540090_w10_m.py

# 21. นับความถี่ของตัวอักษร
def count_character_frequency(text: str) -> dict:
   text = text.lower()
   freq = {}
   
   for w in text:
       if w == " ":
           continue
    
       if w in freq:
           freq[w] += 1
       else:
           freq[w] = 1
           
   return freq
        
print(count_character_frequency("Hello World"))

# 22. หาตัวร่วมในลิสต์สองชุด
def find_common_elements(list1: list, list2: list) -> list:
    intersec = set(list1) & set(list2)
    return list(intersec)

print(find_common_elements([1, 2, 3, 4, 5], [4, 5, 6, 7, 8]))

# 23. จัดรูปแบบชื่อ-นามสกุล
def format_name(full_name: str) -> str:
    name = full_name.title()
    return name

print(format_name("john doe"))

# 24. สร้างลำดับฟีโบนัชชี (Fibonacci Sequence)
def fibonacci_sequence(n: int) -> list:
    a = 0
    b = 1
    result = []
    for i in range(n):
        result.append(a)
        a, b = b, a + b
    return result
    
print(fibonacci_sequence(8))

# 25. ตรวจสอบจำนวนเฉพาะ (Prime Number)
def is_prime(number: int) -> bool:
    if number <= 1:
        return False
    for i in range(2, number):
        if number % i == 0:
            return False
    return True
    
print(is_prime(11))
print(is_prime(10))

# 26. รวมยอดขายจากข้อมูลสินค้า
def calculate_total_sales(sales_data: list) -> float:
    total = 0
    for i in sales_data:
        total += i['price'] * i['quantity']
    return float(total)

print(calculate_total_sales([{'price': 10, 'quantity': 3}, {'price': 5, 'quantity': 10}, {'price': 20, 'quantity': 2}]))

# 27. หาคำที่ยาวที่สุดในประโยค
def find_longest_word(sentence: str) -> str:
    words = sentence.split()
    longest = ""
    
    for i in words:
        if len(i) > len(longest):
            longest = i
            
    return longest  
  
print(find_longest_word("The quick brown fox jumps over the lazy dog"))

# 28. สลับค่า Key และ Value ใน Dictionary
def invert_dictionary(d: dict) -> dict:
    invertd = {}
    for key in d:
        value = d[key]
        invertd[value] = key
        
    return invertd
        
print(invert_dictionary({'a': 1, 'b': 2, 'c': 3}))

# 29. เข้ารหัสซีซาร์ (Caesar Cipher)
def caesar_cipher_encrypt(text: str, shift: int) -> str:
    result = ""
    for i in text:
        if i.islower():
            result += chr((ord(i) - ord('a') + shift) % 26 + ord('a'))
        elif i.isupper():
            result += chr((ord(i) - ord('A') + shift) % 26 + ord('A'))
        else:
            result += i
            
    return result
    
print(caesar_cipher_encrypt("xyz", 3))

# 30. เรียงลำดับตัวเลข (Bubble Sort)
def bubble_sort(numbers: list) -> list:
    for i in range(len(numbers)):
        for x in range(len(numbers) - 1):
            if numbers[x] > numbers[x + 1]:
                numbers[x], numbers[x + 1] = numbers[x + 1], numbers[x]
                
    return numbers
        
print(bubble_sort([5, 1, 4, 2, 8]))