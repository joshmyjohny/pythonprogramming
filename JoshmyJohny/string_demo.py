greeting = "Hello, Python"
print(greeting)

#concatenation - "Hello" + "World" = "Hello World"
first = "Hello"
last = "World"
full = first + " " + last #Hello World
print(full)


#Finding the length of the string - built-in function called len()
#Python Programming
text = "Python Programming"
length = len(text)
print("length: ", length)

# Accessing Charaters from a String
text =  "Hello"
first_letter = text[0]
print(first_letter)

# extract just a part of a string - also called slicing.
phrase = "Python is powerful"
part = phrase[0:6] # index 0-5
print(part)

#lower
original = "Hello World"
lowered = original.lower()
print("lowercase: ", lowered)

# upper method
uppered = lowered.upper()
print("Uppercase: ", uppered)

#strip() method
messy = "   Python  "
cleaned= messy.strip()
print("After strip: ", cleaned)

#replace() method
text = "Java is powerful"
updated =  text.replace("Java", "Python")
print("After replace: ", updated)

#split() method
sentence = "Python is easy to learn"
words = sentence.split()
print("Split result: ", words)

# find() method
text = "Learning Python is fun"
position = text.find("Python")
print("Found at index: ", position)


#isalpha() method
name = "Python"
print(name.isalpha())

mixed = "Python3"
print(mixed.isalpha())

#isdigit() method
num = "2025"
print(num.isdigit())

bad_input = "year2025"
print(bad_input.isdigit())

