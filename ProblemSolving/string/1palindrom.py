def is_palindrom(s):
    empty=[]

    for i in s:
        empty.append(i)
    print(empty)
    i=0
    j=len(empty)-1
    for i in range(j):
       if empty[i]!=empty[j]:
           return "the string is not a palindrom"
       else:
           return f"the string {s} is palindrome"
firststring=input("enter the string:")
print(is_palindrom(firststring))   