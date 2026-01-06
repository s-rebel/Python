vowels=['a','e','i','o','u']
words=input("Enter some words to get vowels from them:")
found=[]

for letter in words:
    if letter in vowels:
        if letter not in found:
            found.append(letter)
        
found.sort()
print(found)
