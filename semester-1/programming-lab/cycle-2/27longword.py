w = (input("Enter words:")).split()
long = max(w, key=len)
print("Longest word:", long)
print("Length of longest word:", len(long))