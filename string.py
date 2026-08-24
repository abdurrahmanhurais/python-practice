#course = "python programming"
#print(course.upper())
#print(course.lower())
#print(course[::-1])

text = input("Enter a word:")
reverse = text[::-1]
if text == reverse:
    print("The word is a palindrome.")
else:
    print("The word is not a palindrome.")
