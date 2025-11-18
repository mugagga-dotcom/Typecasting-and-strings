# strings
#A string is a sequence of characters enclosed in single quotes (') or double quotes (").
#Strings are used to store textual data.

# Practice Questions 1
# 1. Print the first and last character of "Programming"
word="programing"
print(word[0])
print(word[-1])

# 2. Extract the substring "gram" from "Programming" using slicing.
word="programing"
result=word[:3] + word[6:]
print (result)
#The result is proming
# 3. Reverse the string "Python" using slicing.
k="python"
m=k[: :-1]
print(m)
#the result is nohtyp

# Practice Questions 2
# 1. Concatenate "Python" and "Rocks" with a space in between.
first="Python"
second="Rocks"
r=first+" "+second
print(r)
#The result is Python Rocks with a space between the word

# 2. Combine "Data" and "Science" into a single string.
m="Data"
n="Science"
z=m+n
print(z)
# The output is DataScience with out a space between because we were told to join the word

# Practice Questions 3
# 1. Print your name and age using f-strings.
name="NABAKKA MARY"
age="22"
print (f"My name is {name} and i am {age} years old.")

# 2. Use format() to print "I love Python" with a variable storing "Python".
word="python"
print("I love {}".format(word))
# the command will format python and the output is I love Python

# 3. Use % formatting to display "Score: 95%" with a variable score = 95.
score=95
print("score: {}%".format(score))
# the output is 95%

# Practice Questions 4
# 1. Convert "python" to "PYTHON".
word="ptyhon"
print(word.upper())
# The output is PYTHON

# 2. Remove extra spaces from " Data Science ".
list="Data","Science"
new_list="_".join(list)
print(new_list)
#The output is Data_Science

# 3. Replace "Java" with "Python" in "I love Java".
sentence="I love Java"
print(sentence.replace("Java","Python"))
#the word is replaced with python

# 4. Split "apple,banana,cherry" into a list.
text="apple banana cherry"
new_text=text.strip().split()
print(new_text)
# We get a list

# 5. Join ["Python", "is", "fun"] with spaces to form a sentence.
word=["python","is","fun"]
new_word=" ".join(word)
print(new_word)
# The result is python is fun

#  charactPractice Questions 5
# 1. Print "Hello" and "Python" on two separate lines.
text=["Hello"and"Python"]
print

# Practice Questions 6
# 1. Change "Python" to "Pyxhon" by creating a new string.
word ="python"
new_word="p"=word[1:]
print(new_word)
#The word will be printed

# 2. Try changing a character directly and note the error.
word="character"
word[0]="c" #Trying to modify the string
print(word)
# the object does not support item assignment