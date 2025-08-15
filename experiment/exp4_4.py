#abecedarian series :-
def series(user_input):
    words=user_input.split()
    expected_leter="a"

    for word in words:
        if word[0].lower()!=expected_leter:
            return False
        expected_leter = chr(ord(expected_leter)+1)

        if expected_leter>"z":
            break

    return  True
user_input=input("enter the string:")    
result=series(user_input)
print(f"the given string {user_input} an abecedarian  is {result}")

txt="warana" [::-1]
print(txt)
