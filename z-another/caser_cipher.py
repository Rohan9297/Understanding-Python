# caser_sipher:-here the encryption
letter=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','r','s','t','u','v','w','x','y','z',]
def encryption(plain_text,shift_key):
    cipher_text=""
    for char in plain_text:
        if char in letter:
            position=letter.index(char)
            new_position=(position+shift_key)%26
            cipher_text+=letter[new_position]
        else:
            cipher_text+=char
    print(f"here is the after encryption {cipher_text}")    
def decryption(cipher_text,shift_key):
    plain_text=""
    for char in cipher_text:
        if char in letter:
            position=letter.index(char)
            new_position=(position-shift_key)%26
            plain_text+=letter[new_position]
        else:
            plain_text+=char

    print(f"here is the after decryption {plain_text}")    

wanna_end=False
while not wanna_end:
    what_to_do=input("type of 'encrypt' for encryption,type'decrypt'for decryption\n")
    text=input("type your message:\n")
    shift=int(input("entr the shift key:\n"))
    if what_to_do=="encrypt":
        encryption(plain_text=text,shift_key=shift)
    elif what_to_do=="decrypt":
        decryption(text,shift)
    play_again=input("yes or no ")    
    if play_again=='no':
        wanna_end=True
        print("heve a nice day ! bye ...")    

