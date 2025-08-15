size=input("which size you wanta to (small/medium/large)?")
price=0
if size== "small" or size=="SAMLL" :
    price=price+100
elif size=="medium"or size=="MEDIUM":
    price+=150
else:
    price+=200

add_pepperoni=input("do you want pepperoni? (yed or no)")
if add_pepperoni=="small"or add_pepperoni=="SMALL":
    price+=30
else:
    price+=50
extra_cheeez=input("if you want some extra cheez (yes or no)")
if extra_cheeez=="yes"or extra_cheeez=="YES":
    price+=20

print(f"your bill with your food is {price} ") 

