numbers = [23, 67, 89, 12, 5]
even = 0
odd = 0
for i in range(len(numbers)):
    if numbers[i] % 2 ==0:
        even += 1
    else:
        odd += 1
print("Even:",even)
print("Odd:",odd)