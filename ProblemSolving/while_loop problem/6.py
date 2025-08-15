# count consonants in string 
word=input("enter the word to check")
count=0
vowels="aeiou"
index=0
while index < len(word):
    if vowels not in word:
        count+=1

    else:
        print(f"{vowels} is arrived")
    print(" ")    
print(count)        

