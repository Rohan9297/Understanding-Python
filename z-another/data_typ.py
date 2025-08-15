# num=int(input("enter the number:"))
# if num%2==0:
#   print("given nuber is even number")
# else:
#   print("given numebr is odd number")


# # to find out hte lsrgest no among the number
# num1=int(input("enter the number :"))
# num2=int(input("enter the second number"))
# num3=int(input("enter the second number:"))
# print("greatest number is :\n")
# if num1>num2 & num1>num3:
#   print(num1)
# elif num2>num1 & num2>num3:
#   print(num2)  
# else:
#   print(num3)
#   #nested if else  and elif statement
# #write a programe to the given year is leap year not 
# year=int(input("enter the year:"))

# if year%4==0:
#   print(f"leap year is { year}")
# else:
#   print(f"entered year is not leap year  :")
  #Write a program that checks if the entered username and password match the stored values.
stored_name="rohan0809"
stored_passwd="1234"
user_name=input("entr the usernameL:")
passwd=input("enterd the password:")
if user_name==stored_name and stored_passwd==passwd:
 print("the given username as wellas password is correct")
else:
 print("invalid :")
