def occurance_of_letter(s):
    letter_count={}
    for char in s:
        char=char.lower()
        if char.isalpha():
            if char in letter_count:
                letter_count[char]+=1

            else:
                letter_count[char]=1
    return letter_count

s=input("enter the string :")    
result=occurance_of_letter(s)
for letter,count in result.items():
    print (f"{letter}:\t {count}\n")