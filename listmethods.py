#1.add an element to a list
def add(l,n):
    l.append(n)
    return l
print(add([1,2,3],4))
#2.remove an element from a list
def remove(l):
    l.remove(3)
    return l
print(remove([1,2,3,4]))
#3.find maximum in list
def max_num(l):
    return max(l)
print(max_num([4,7,1,9]))
#4.find minimum in list
def minimum(l):
    return min(l)
print(minimum([4,7,1,9]))
#5.sum of all elements in list
def sum_nums(l):
    return sum(l)
print(sum_nums([1,2,3])) 
#6.count occrrence of a element
def count_nums(l,m):
    return l.count(m)
print(count_nums([1,2,2,3,2],2))
#7.reverse a list
def reverse(l):
     l.reverse()
     return l
print(reverse([1,2,3]))
#8 sort a list
def sort_list(l):
    l.sort()
    return l
print(sort_list([4,3,2,1]))
#9 remove duplicatesn from list
def remove(l):
    return list(set(l))
print(remove([1,2,2,3]))
#10.merge two lists
def merge(l1,l2):
    l1.extend(l2)
    return l1
print(merge([1,2],[3,4]))
#11.find common elements in two lists
def common(l1,l2):
    n=[]
    for i in l1:
        if i in l2 and i not in n:
            n.append(i)
    return n
print(common([1,2,3],[2,3,4]))
#12.print even numbers in a list
def even(l):
    n=[]
    for i in l:
        if i%2==0:
            n.append(i)
    return n
print(even([1,2,3,4]))
#13.print odd numbers in a list
def odd(l):
    n=[]
    for i in l:
        if i%2!=0:
            n.append(i)
    return n
print(odd([1,2,3,4]))
#14.check if list is palindrome
def palindrome(l):
    m= l[::-1]
    if l==m:
       return True
    else:
        return False
print(palindrome([1,2,1]))
#15.count positive,negative,zero
def count(l):
    p_count=0
    n_count=0
    z_count=0
    for i in l:
        if i>0:
            p_count+=1
        elif i<0:
            n_count+=1
        else:
            z_count+=1
    return p_count ,n_count ,z_count
p,n,z=count([0,-1,1,-3,4])
print("positive:",p)
print("negitive:",n)
print("zero:",z)
#16.find second largest number in list
def s_largest(l):
    m=list(set(l))
    m.sort()
    return m[-2]
print(s_largest([1,3,4,5,0]))
#17.find second smallest number in list
def s_smallest(l):
    n=list(set(l))
    n.sort()
    return n[1]
print(s_smallest([5,1,4,2,3]))
#18.copy list to another list
def copy(l):
    m=l.copy()
    return m
print(copy([1,2,3]))
#19.print all prime numbers in list
def prime(l):
    n=[]
    for i in l:
        count=0
        for j in range(2,i):
            if i%j==0:
               count+=1
        if i>1 and count==0:
            n.append(i)
    return n
print(prime([1,2,3,4,5]))
#20.replace all zeros with a given number
def replace(l,num):
    n=[]
    for i in l:
        if i==0:
            n.append(num)
        else:
            n.append(i)
    return n
print(replace([0,2,0,4],-1))
