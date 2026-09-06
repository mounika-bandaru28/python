import modules
print(modules.add(30,40))
import math
print(math.sqrt(16))
print(math.pi)
print(math.factorial(6))
print(math.gcd(95,85))
import datetime
print(datetime.datetime.today())
import random
dice=random.randint(1,6)
print(dice)
otp=random.randint(100000,999999)
print(otp)
opt=""
for i in range(1,7):
    opt+=str(random.randint(0,9))
print(opt)
print(random.choices(["mouni","manju","meggi"]))
print(math.ceil(4.2))
print(math.floor(4.8))
print(math.pow(2,3))
import time
print(time.ctime())
print("hello")
time.sleep(2)
print("welcome")
print(random.randrange(1,20,2))
numbers=[1,2,3,4,5]
random.shuffle(numbers)
print(numbers)
import calendar
print(calendar.month(2026,9))
print(calendar.isleap(2028))
import os
print(os.getcwd())
print(os.listdir())

print("folder created")
print(os.path.exists("sample.txt"))
import sys
print(sys.version)
print(sys.argv)
print("start")

import statistics
numbers=[10,20,30,40,50]
print(statistics.mean(numbers))
print(statistics.median(numbers))
print("mode:",statistics.mode(numbers))