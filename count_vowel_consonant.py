word = "Hello World"
vowels = 0
consonants = 0
for i in range(len(word)):
    ch = word[i].lower()
    if ch in "aeiou":
        vowels += 1
    elif ch>='a' and ch<='z':
        consonants += 1
print("Vowels:", vowels)
print("Consonants:",consonants)