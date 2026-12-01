word = "hello"
rev = ""
for i in range(len(word)-1,-1,-1):
    rev = rev + word[i]
print(rev)

#using slicing operator
rev = word[::-1]
print(rev)