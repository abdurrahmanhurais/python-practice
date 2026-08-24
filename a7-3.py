text =input("enter a word:")
char = input("enter a character to count:")
count = 0
for c in text:
    if c == char:
        count += 1

print(f"The character '{char}' appears {count} times in the word '{text}'.")