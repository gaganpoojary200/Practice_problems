# n = 59386
# lst = []
# while n > 0:
#     digit = n % 10
#     lst.append(digit)
#     n = n // 10
# print(max(lst))

n = 59386
largest = 0
while n > 0:
    digit = n % 10
    if digit > largest:
        max = digit
    n = n // 10
print(largest)