# Basic Tasks 
# Even and odd numbers
num = int(input("Enter the number: "))
if num % 2 == 0:
    print("Even number")
else:
    print("Odd number")
# positive, negative or zero


num2 = int(input("Enter the Number: "))
if num2 > 0:
    print("its positive number")
elif num2 < 0:
    print("Its negative ")
else:
    print("Its zero ")
# simple login


vara  = "pyton123"
password = input("Enter the password: ")
if password == vara:
 print("Access Granted")   
else:
    print("Access Denied") 
#Medium level Tasks (logic Building)


num3= int((input("Enter the first number: ")))
num4 = int((input("Enter the second number: ")))
operator = input("Enter the operator: ") 
if operator == '+':
   print( num3+num4)
elif operator == '-':
    print(num3-num4)
elif operator == '*':
    print(num3*num4)
else:
    print(num3/num4)
# age category finder


age = int(input("Enter your age: "))
if age < 13:
    print("child")
elif age >= 13 and age <= 19:
 print("teenager")
elif age>=20 and age <= 51:
   print("Adult")
else:
   print("senior")
# Number gussing game


secret = 7
guss = ""
while guss != secret:
   guss= int(input("Enter the scret no: "))
print("correct")
# tough Task

attempt = 0
tottal_attempt = 3
name = "rehman"
password = "rehman123"
nam = ""
passw = ""
out_of_attempt = False
while name!=nam and password!= passw and not(out_of_attempt):
   if attempt<tottal_attempt:
      nam = input("Enter the Name: ")
      passw = input("enter the password: ")
      attempt+=1
   else:
      print("account locked")
out_of_attempt = True
if out_of_attempt:
   print("Welcome", name  )
# mmanu driven AtM simulater



balance=10000
print("Balance\nwithdraw money\n deposit money \n Exit")
user=input("enter the option: ")
if user=="balance":
   print("your balance is" , balance)
elif user=="withdraw":
   draw=int(input("How much you with draw money: "))
   print(balance-draw)
elif user=="deposit":
   posit=int(input("how much you deposit money"))
   print(balance+posit)
if user=="Exit":
   print("you Exit")
  #table genrated



user=int(input("Enter the number: "))
i=1
while i<=10:
   print(user, "*", i, "=", user*i)
   i+=1

   # password strength checker


pasw=input("enter the password: ")
if not len(pasw) == 8:
    print("week password")
elif not pasw.isalnum():
    print("week password")
elif not pasw.istitle():
    print("week pasword")
else:
    print("strong password")

   

      
   


