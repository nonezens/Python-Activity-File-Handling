text = 'Python is a programming language n'
count = []
for char in text:
    if char in ('a', 'e', 'i', 'o', 'u'):
        count += char

print("The number of vowels: " + str(len(count)))
