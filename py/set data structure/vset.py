v={'a','e','i','o','u'}
w=input("Enter the string to search vowels:")
s=set(w)


print("The vowels:",sorted(s&v))
