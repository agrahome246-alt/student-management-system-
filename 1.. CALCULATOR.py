# project calculator
# 3 steps to build calculator pogram
#   1.  functions for operation
#   2.  user input
#   3.   print result

# function for operation:
def add(num1,num2):
    add=num1+num2
    return add

def sub(num1,num2):
    sub=num1-num2
    return sub

def mul(num1,num2):
    mul=num1+num2
    return mul

def div(num1,num2):
    div=num1/num2
    return div

def per(num1,num2):
    per=(num1%num2)
    return per

def avg(num1,num2):
    avg=((num1+num2)/2)
    return avg

# user input
print("please selct the operations:\n"\
         "1.ADDITION\n"\
         "2.SUBTRACTION\n"\
         "3.MULTIPICATION\n"\
         "4.DIVISION\n"\
         "5.PERCENTAGE\n"\
         "6.AVERAGE\n")
select=int(input("select operation from 1,2,3,4,5,6:"))

num1=int(input("enter first number:"))
num2=int(input("enter second number:"))

# print result

if select==1:
    print((num1+num2))


elif select==2:
    print((num1-num2))
    


elif  select==3:
    print((num1*num2))


elif select==4:
    print((num1/num2))


elif  select==5:
    print((num1%num2))


elif select==6:
    print(((num1+num2)/2))   

else:
    print("INVALID OPERATION TRY AGAIN")














































































