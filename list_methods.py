list_1=[1,2,2,3,4,5,5,6,7,8,9,10]
def append_element():
    print("TO APPEND ELEMENT")
    a=input("enter element:")
    list_1.append(a)
    print("ELEMENT APPENDED")
    print(list_1)
append_element()   
def insert_element():
    print("TO INSERT ELEMENT")
    a=input("enter element:")
    b=int(input("enter index:"))
    list_1.insert(b,a)
    print("ELEMENT INSERTED")
    print(list_1)
insert_element()
def del_element():
    print("TO DELETE ELEMENT")
    a=input("enter index:")
    if a<=len(list_1):
        del list_1[a]
        print("ELEMENT DELETED")
        print(list_1)
    else:
        print("invalid index")
del_element()
def remove_element():
    print("TO REMOVE ELEMENT")
    a=input("enter element:")
    if a in list_1:
        list_1.remove(a)
        print("ELEMENT removed")
        print(list_1)
    else:
        print("element not in list")
remove_element()
def pop_element():
    print("TO POP ELEMENT")
    a=int(input("enter index:"))
    if a in list_1:
        x=list_1.pop(a)
        print("ELEMENT POPPED")
        print(list_1)
        print("popped element",x)
    else:
        print("element not in list")
pop_element()
def length_element():
    print("TO FIND LENGTH")
    print("LENGTH OF LIST:", len(list_1))
length_element()
def count_element():
    print("TO COUNT ELEMENT")
    a = input("enter element:")
    print("COUNT:", list_1.count(a))
count_element()
def index_element():
    print("TO FIND INDEX")
    a = input("enter element:")
    if a in list_1:
        print("INDEX:", list_1.index(a))
    else:
        print("ELEMENT NOT FOUND")
index_element()
def min_element():
    print("TO FIND MINIMUM ELEMENT")
    print("MINIMUM ELEMENT:", min(list_1))
min_element()
def max_element():
    print("TO FIND MAXIMUM ELEMENT")
    print("MAXIMUM ELEMENT:", max(list_1))
max_element()
def reverse_element():
    print("TO REVERSE LIST")
    list_1.reverse()
    print("LIST REVERSED")
    print(list_1)
reverse_element()
