a = input("Enter the string: ")

for chara in a:
    if(chara.isupper()): print(f"{chara} is uppercase character.")
    else: print(f"{chara} is lowercase character.")