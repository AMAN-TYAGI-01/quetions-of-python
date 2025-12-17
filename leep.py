# year=int(input("enter any year"))
# if(year%4==0 and year%100!=0)or(year%400==0 and year%100==0):
#     print("leep year")
# else:
#     print("not a leep year")    

# swap number
# a=int(input("enter first number"))
# b=int(input("enter second number"))
# temp=a
# a=b
# b=temp
# print('first number is:',a)
# print('second number is:',b)


# table print
# t=int(input("enter any number"))
# for i in range(1,11):
#     print(t,'x',i,'=',t*i)


# random number
import random
def password():
    n=int(input("enter how many number password"))
    char='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz1234567890@#$%&*'
    return ''.join(random.choice(char) for i in range(n))
print(password())    
   