numbers = [2,4,6,2,8,4]
duplicate = False
for i in range(len(numbers)):
    for j in range(i+1,len(numbers)):
        if numbers[i] == numbers[j]:
            duplicate = True
if duplicate:
    print("Duplicate exist")
else:
    print("Duplicate does not exist")