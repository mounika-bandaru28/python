#1 Double the Number
#Write a lambda function to double a given number.
double=lambda x:x*2
print(double(15))
#2.Find Remainder
#Write a lambda function to find the remainder when one number is divided by another.
remainder =lambda x,y:x%y
print(remainder(25,4))
#3.Check Divisibility by 5
#Write a lambda function to check whether a number is divisible by 5.
divisibility=lambda x:x%5==0
print(divisibility(25))
#4.Find Minimum of Two Numbers
#Write a lambda function to find the smaller of two numbers.
minimum=lambda x,y:min(x,y)
print(minimum(45,32))
#5.Convert Celsius to Fahrenheit
#Write a lambda function to convert Celsius into Fahrenheit.
#Formula: (C × 9/5) + 32
fahrenheit=lambda c:(c*9/5)+32
print(fahrenheit(30))
#6.Using map() – Add 5
#Use map() and lambda to add 5 to every number.
add=map(lambda l:l+5,[10,20,30,40,50])
print(list(add))
#7.Using map() – Convert to Uppercase
#Given:
#names = ["aparna", "ravi", "priya", "kiran"]
#Use map() and lambda to convert all names to uppercase.
upper=map(lambda m:m.upper(),["aparna","ravi","priya","kiran"])
print(list(upper))
#8.Using filter() – Find Adult Ages
#Given:
#ages = [12, 18, 25, 15, 30, 10, 22]
#Use filter() and lambda to find ages 18 and above.
ages=filter(lambda x:x>=18,[12,18,25,15,30,10,22])
print(list(ages))
#9.Using filter() – Find Long Names
#Given:
#names = ["Ram", "Aparna", "Ravi", "Priyanka", "Sai"]
#Use filter() and lambda to find names having more than 4 characters.
longnames=filter(lambda x:len(x)>4,["Ram", "Aparna", "Ravi", "Priyanka", "Sai"])
print(list(longnames))
#10.Using sorted() – Sort Students by Marks
#Use sorted() and lambda to sort students based on marks from highest to lowest.
students= [("Aparna", 85),("Ravi", 72),("Priya", 95),("Kiran", 65)]
marks=sorted(students,key=lambda x:x[1],reverse=True)
print(list(marks))
