# check the given strin is palindrome

# using for loop

word=input("enter the word :")
length=len(word)
is_palindrome=True
for letter in range((length//2)):# here the word is iterate up to the half word only 
    if word[letter]!=word[length-1-letter]:

        is_palindrome=False
        break

if is_palindrome:
    print("the give word has palindrome property")
else:
    print("the given word is not a palindrome")

# and also we can solve the problem slicing 

reversed_word=word[::-1]
if word == reversed_word:
    print("string is palindrome")
else:
    print("the given string is not a palindrome")
