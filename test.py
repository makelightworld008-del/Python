def add(a,b):
    return a+b

def subtract(a,b):
    return a-b

def multiply(a,b):
    return a*b

def divide(a,b):
    return a/b
#try:
    a= float(input ("enter first number :"))
    b=float(input("enter second number:"))
    choice=input("enter +,-,*,/:")

if  choice =="+":
    print("result:",add(a,b))

elif choice  =="-":
    print("result:" , subtract(a,b))

elif choice =="*":
    print("result:" , multiply(a,b))
elif choice =="/":
 print("result:", divide(a,b))

else:
    print("invalid choice")

#except ZeroDivisionError: 
print("cannot divide by zero!")

#except ValueError:
print("enter a number only.")
 


    