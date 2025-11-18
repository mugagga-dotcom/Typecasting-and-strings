# Type casting
#Type casting is the process of converting a value from one data type to another.
#In Python, casting can be implicit (automatic) or explicit (manual) using built-in functions.

#Practice questions 1
# 1 What is the type of the result when you add an integer 7 to a float 2.3?
num_int= 7
num_float = 2.3
result = num_int + num_float
print(result)
# The output is be 9.3

 #2. Try this code and predict the output:
x = 4
y = 5.0
z = x+y
print(z, type(z))
# the output is 9.0  <class 'float'>

#Practice questions 2
# 1. Convert the string "250" into an integer and subtract 50. What is the result?
num_str = "250"
num_int = int(num_str)
print(num_int - 50) #output:200

# 2. What happens if you try int("hello")? Explain.
greet= ("hello")
print(greet)
# Hello will be printed because its an integer since its in ""

# Practice questions 3
 #1. Convert the integer 12 to a float and multiply by 3.5. What is the result
x=float(12)
print(x) # The result is 12.0
print(x*3.5) # The result is 42.0

 #2. Convert 0 to a float. What is the type and value?
m=float(0)
print(m) # the result is 0.0
print(type(m)) # the result is <class 'float'>

#practice questions 4
# 1. Convert 7.89 into an integer. What is the result?
string_value=str(7.89)
print(string_value,type(string_value))
num=int(7.89)
print(num,type(num)) #the result is 7 <class 'int'>

# 2. If x = 12.0, convert it to int. Does the value change?
x=12.0
y=int(12.0)
print(y)
# The value does not change

# Practice Questions 5
 # 1. Convert the integer 100 to a string and concatenate it with " apples".
w=100
result=str(100) + "apples"
print(result)
# The output is 100apples

# 2. What is the result of:
num = 45
print("Number: " + str(num))
#The result is Number:45

 # Practice Questions 6
 # 1. Convert "7.2" to a float and add 2.8. What is the result? 
m=float("7.2")
result=(m+2.8)
print(result)
# The result is 10.0

# 2. Convert "10" to float and multiply by 3. What is the output?
n="10"
y=float(n)
result=(y*3)
print (result)
# The output is 30.0

 # Practice Questions 7
 #1. What is the boolean value of [] and [0]?
m = []
a = bool([])
print(a)
# output is false

n = [0]
x = bool([0])
print(x)
# output is true

 #2. Predict the result:
x = ""
y = bool(x)
print(y)
# the result is false

#3. Convert 5 to boolean. What is the result?
a = 5
n = bool(a)
print(n)
# output is true

# Practice Questions 8
# 1. Using the table, convert 3.7 to integer and float. Show types.
q = 3.7
pq = int(q)
print(pq) # output is 3
print(type(pq)) # output is < class 'int'>
q = 3.7
b = bool(q)
print(b) # output is true
print(type(b)) # output is <class 'bool'>

# 2. Convert "0" to boolean. What is the result?
x = "0" 
m = bool("0")

# Challenge Practice Questions

# 1. Ask the user for two numbers as input, convert them to integers, add them, and
# display the result.
p=input("Enter first number:")
b=input("Enter second number:")
num=int(p)
num2=int(b)
n=num+num2
print(n)
#The output is according to what numbers the user has entered

# 2. Ask the user for their age as a string input, convert to integer, and print a message: 
# You are <age> years old
age= input( "enter your age:")
age4=int(age)
print("You are",age4, "years old")
#the user has to input their age and its the answer

# 3. Convert a float 12.75 to integer, string, and boolean. Print the value and type for
# each conversion.
mary=12.7
w=int(mary)
print(w,type(w))
