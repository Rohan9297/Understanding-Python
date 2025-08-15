print("welcome to the hangman Game:")
import random
lives=6
word_list=['arjun','karn','shri krishn','duryodhan']
chosen_word=random.choice(word_list)
print(chosen_word)

null_list=[]
for i in range(len(chosen_word)):
    null_list+='_'
print(null_list)
game_over=False
while not game_over: #
    guessed_letter=input("enter the letter:")
    for position in range(len(chosen_word)):
        letter=chosen_word[position]
        if letter==guessed_letter:
            null_list[position]=guessed_letter
    print(null_list) 
    if guessed_letter not in chosen_word:
        lives -=1
        print(f"you have remaining 6 out of{lives} ")
        if lives==0:
            game_over=True
            print("you lose")
            
    if '_' not in null_list:
        game_over=True
        print('you win')
    #     letter+=guessed_letter
    #     null_list.insert(1,guessed_letter)  
    # print(null_list)    

