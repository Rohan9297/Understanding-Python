import random
letter=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','r','s','t','u','v','A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','R','S','T','U','V']
numbers=['1','2','3','4','5','6','7','8','9','0']
symbol=['!','#','@','$','%','^','&','*','?']
print("welcome to the password generstor:")
n_letter=int(input("how many letter you would you want to in password:"))
n_number=int(input("how many numbrs you would you want to in password:"))
n_symbol=int(input("how many symbol you would you want to in password:"))
password_list=[]

for i in range(1,n_letter+1):#it generat 1 2 3 4 to input generator
 char=random.choice(letter)
 password_list+=char

for i in range(1,n_symbol+1): 
 sym=random.choice(symbol)
 password_list+=sym


for i in range(1,n_number+1): 
 num=random.choice(numbers)
 password_list+=num
random.shuffle(password_list)
#print(password_list)

password=""
for char in password_list:
 password+=char
print(password)
