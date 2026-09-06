from itertools import chain 
def combine_lists():
    list1=[1,2,3]
    list2=[4,5,6]
    return list(chain(list1,list2))
print(combine_lists())