#1 remove spaces from given text
def new(n):
    return n.replace(" ","")
print(new("he llo wor ld"))
#2 reverse a string
def rev(n):
    return n[::-1]
print(rev("hello"))
#3 treverse a string after removing spaces
def remove(n):
    return n.replace(" ","")
m=remove("he llo world")
print(m[::-1])
#4 convert snake case to camel case
def space(n):
     text=n.split("_")
     st=text[0]
     for i in text[1:]:
         st=st+i.capitalize()
     return st
m=space("my_variable_name") 
print(m)
#5
def pascal(n):
    text=n.split("_")
    st=""
    for i in text:
        st=st+i.capitalize()
    return st
print(pascal("my_Variable_Name"))
#6 convert camel case to snake case
def snake(n):
    text=""
    for i in n:
        if i.isupper():
            text+="_"+i.lower()
        else:
            text+=i
    return text
print(snake("myVariableName"))
#7 convert camel case to pascal case
def pascal(n):
    return n[0].upper()+n[1:]
print(pascal("myVariable"))
#8 convert pascal case to camel case
def camel(m):
    return m[0].lower()+m[1:]
print(camel("MyVariable"))
#9 convert pascal case to snake case
def snake(n):
    text=""
    for i in n:
        if i.isupper() and text:
            text+="_"+i.lower()
        else:
            text+=i.lower()
    return text
print(snake("MyVariable"))
#10 convert text to camel case
def camel(m):
    text=m.split()
    st=text[0]
    for i in text[1:]:
        st+=i.capitalize()
    return st
print(camel("hello world example"))
#11 convert text to snake case
def snake(n):
    return n.lower().replace(" ","_")
print(snake("hello world example"))
#12 convert text to pascal case
def pascal(m):
    text=m.split()
    st=""
    for i in text:
        st+=i.capitalize()
    return st
print(pascal("hello world example"))
#13 swap upper and lower
def swap(m):
    text=""
    for i in m:
        if i.isupper():
            text+=i.lower()
        elif i.islower():
            text+=i.upper()
    return text
print(swap("HeLLo"))
#14 separate digits from text
def digits(n):
    digit=""
    for i  in n:
        if i.isdigit():
            digit+=i
    return digit
print(digits("abc123d4"))
#15 print uppercase,lowercase,digits and special characters separately
def each_type(m):
    upper=""
    lower=""
    digits=""
    special=""
    for i in m:
        if i.isupper():
            upper+=i
        elif i.islower():
            lower+=i
        elif i.isdigit():
            digits+=i
        else:
            special+=i
    print("uppercase:", upper)
    print("lowercase:",lower)
    print("digits:",digits)
    print("special characters:",special)
each_type("Abc123!@#")
#16 count of upper case,lower case,digits and special characters.
def each_type(m):
    upper=0
    lower=0
    digits=0
    special=0
    for i in m:
        if i.isupper():
            upper+=1
        elif i.islower():
            lower+=1
        elif i.isdigit():
            digits+=1
        else:
            special+=1
    print("uppercase:", upper)
    print("lowercase:",lower)
    print("digits:",digits)
    print("special characters:",special)
each_type("AbC@123x!")
#17 check password strength
def check(n):
    upper=False
    lower=False
    digit=False
    special=False
    for i in n:
        if i.isupper():
            upper=True
        elif i.islower():
            lower=True
        elif i.isdigit():
            digit=True
        else:
            special=True
    if upper and lower and digit and special:
        return "Strong Password"
    else:
        return "Weak password"
print(check("Pass123!"))
#18 Remove duplicates in a given input.
def duplicates(n):
    text=""
    for i in n:
        if i not in text:
            text+=i
    return text
print(duplicates("aabbccde"))
#19 print duplicates in a given input.
def duplicates(m):
    text=""
    for i in m:
        if m.count(i)>1 and i not in text:
            text+=i
    return text
print(duplicates("aabbccde")) 
#20 print next characters in a given string
def next(m):
    text=""
    for i in m:
        text+=chr(ord(i)+1)
    return text
print(next("abc"))