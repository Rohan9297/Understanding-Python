# reverse each ward in sequance 

string="hello world"
reverse_string=string.split()
for word in reverse_string:
    i = len(word)-1
    while i>=0:
        print(word[i],end="")
        i-=1

    print(end=" ")

