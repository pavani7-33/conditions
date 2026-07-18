#if conditions by using comparision operators
#<,>,<=,>=,!=,==
'''a=10
if a<1:
    print("true")'''



''''a=10
if a>1:
    print("true")'''


''''a=10
if a<1:
    print("true")'''


'''a=5
b=7
if a<=b:
    print("true")'''


'''a=15
b=7
if a>=b:
    print("true")'''


'''a=3
b=6
if a!=b:
    print("not equal")'''


'''a=5
b=5
if a==b:
    print("equal")'''


'''a=int(input("a value"))
b=int(input("b value"))
if a>b:
    print("greater")'''

'''a=int(input("a value"))
if a!=20:
    print("true")'''


'''a="python"
if a=="python":
    print("true")'''


'''a=input("data")
if a=="python":
    print("true")'''


#if condition using logical operators
#and ,or,not(&,|)

'''a=10
b=8
if a>b and a<b:
    print("true")'''

'''a=2
b=4
if a<b and a>b:
    print("true")'''
    

'''a=5
b=8
if a<=b and b>=a:
    print("true")'''

'''a=9
b=11
if a!=b and b==a:
    print("true")'''

'''a=1
b=8
if a<b or b>a:
    print("true")'''


'''a=8
b=12
if a<=b or b<=a:
    print("true")'''

'''a=2
b=4
if a!=b or b==a:
    print("true")'''

'''a=1
b=8
if not a<b:
    print("true")'''

'''a=5
b=8
if not a>b:
    print("true")'''

'''a=1
b=8
if not a<b and b>a:
    print("true")'''

'''a=1
b=8
if not a<b or b>a:
    print("true")'''



'''a=int(input("a value"))
b=int(input("b value"))
if a<b and b>a:
    print("true")'''


#if condition using identify operators
#is,is not
'''a=2
if type(a) is int:
    print("it is int")'''

'''a=2
if type(a) is not int:
    print("it is int")'''


'''a=4.5
if type(a) is float:
    print("yes float")'''

'''a=3.4
if type(a) is not float:
    print("wrong")'''

'''a="hello"
if type(a) is str:
    print("hello")'''

'''a=int(input("enter the value"))
if type(a) is int:
    print("true")'''

#if condition by using membership operators
#in,not in
'''a=[10,20,30,40,50,60]
if 50 in a:
    print("true")'''

'''a=[10,20,30,40,50,60]
if 30 not in a:
    print("true")'''

'''a=[10,20,30,40,50]
if 60 not in a:
    print("true")'''

'''a=int(input("a value"))
if 40 in a:
    print("true")'''#error

'''a=[2,3,4,5,6,7,8,9,10]
b=int(input("value"))
if b in a:
    print("true")'''


#if-else conditions by using comparision operators
'''a=2
b=4
if a<b:
    print("true")
else:
    print("false")'''

'''a=2
b=4
if a>b:
    print("true")
else:
    print("false")'''


'''a=2
b=6
if a!=b:
    print("true")
else:
    print("false")'''

'''a=int(input(" a value"))
b=int(input("b value"))
if a<b:
    print("less")
else:
    print("true")'''
    
    
    
# if -else condition by using logical operator
'''a=10
b=20
if a<b and b>a:
    print("true")
else:
    print("false")'''

'''a=10
b=4
if a<=b or b>=a:
    print("yeah")
else:
    print("noo")'''

'''a=3
b=5
if not a>b and b<a:
    print("true")
else:
    print("false")'''

'''a=int(input("enter a value"))
b=int(input("enter b value"))
if a<b and b>a:
    print("excellent")
else:
    print("poor")'''


# if-else conditions using identifiers
#is,is not
'''a=4
if type(a) is int:
    print("yes")
else:
    print("false")'''


'''a=2
if type(a) is not float:
    print("true")
else:
    print("false")'''


'''a=int(input("enter number1"))
if type(a) is int:
    print("int")
else:
    print("not int")'''


#if-else conditions using membership operators

'''a=[10,20,30,40,50]
if 30 in a:
    print("it is there")
else:
    print("not there")'''

'''a=[10,20,40,90,80]
if 100 not in a:
    print("true")
else:
    print("false")'''

'''a=[90,80,70,60,50]
b=int(input("enter value"))
if b in a:
    print("true")
else:
    print("false")'''


#if-elif-else
#only one condition will be true
'''a=10
b=20
if a<b:
    print("less")
elif b>a:
    print("greater")
else:
    print("true")'''



'''a=10
b=20
if a==b:
    print("less")
elif a!=b:
    print("not equal")
else:
    print("true")'''


'''a=10
b=20
if a<b and b<a:
    print("less")
elif a>b or b>a:
    print("greater")
elif a!=b:
    print("not equal")
else:
    print("true")'''
# if elif if using identify operators
'''a=10
if type(a) is int :
    print("it is int")
elif type(a) is not int:
    print("not int")
else:
    print("false")'''

# if-elif-if using membership operators
'''a=[20,30,40,50,60]
if 70 in a:
    print("it is there")
elif 30 not in a:
    print("true")
else:
    print("false")'''


#multiple if
#all conditions must true
#comparision
'''a=3
b=5
if a<b:
    print("less")
if b>a:
    print("greater")'''

'''a=7
b=10
if a==b:
    print("less")
if b>a:
    print("greater")
if a!=b:
    print("false")'''

#logical
'''a=7
b=10
if a<b and b>a:
    print("less")
if b>a and a==b:
    print("greater")
if a!=b:
    print("false")'''

# identifier
'''a=7.8
if type(a) is int:
    print("int")
if type(a) is not int:
    print("not int")'''

#membership
'''a=[1,2,3,4,5,6,7]
b=5
if b in a:
    print("yes")
if b not in a:
    print("not there")'''


#nested if
'''a=6
b=8
if a<b:
    print("less")
    if a!=b:
      print("not equal")'''


'''a=6
b=8
if a==b:
    print("less")
    if a!=b:
        print("not equal")'''

'''a=12
b=20
if a<b:
    print("less")
    if a==b:
        print("not equal")
    else:
        print("true")'''


'''a=10
b=20
if a<b:
    print("less")
    if a==b:
        print("not equal")
    elif b<a:
        print("greater")
    else:
        print("true")'''

'''a=6
b=8
if a>b:
    print("less")
    if a!=b:
        print("not equal")
else:
    print("false")'''

'''a=6
b=8
if a==b:
    print("less")
    if a>b:
        print("not equal")
    else:
        print("true")
else:
    print("false")'''

