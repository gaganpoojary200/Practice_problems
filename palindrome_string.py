word = "hello"
rev = ""
for i in range(len(word)-1,-1,-1):
    rev = rev + word[i]
print(rev)
if word == rev:
    print("Palindrome")
else:
    print("Not a palindrome")

#using slicing operator
print(word == word[::-1])