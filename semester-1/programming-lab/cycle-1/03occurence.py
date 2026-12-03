text = input("Enter a line:")
words = text.split()
for word in words:
    if word not in words[:words.index(word)]:
        print(word, ":", words.count(word))
