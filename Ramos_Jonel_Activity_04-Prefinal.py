text = input("Enter a Sentence: ")
before, sep, after = text.partition(' ')
print("First word: " + before)
before, sep, after = text.rpartition(' ')
print("Last word:: " + after)
before, sep, after = text.partition(' ')
middle = after.rpartition(' ')
print("Middle part : ", middle[0])

