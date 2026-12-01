numbers = [23, 67, 89, 12, 5]
target = 67
exist = False
for i in range(len(numbers)):
    if numbers[i] == target:
        exist = True        
if exist:
    print("Element found")
else:
    print("Element not found")