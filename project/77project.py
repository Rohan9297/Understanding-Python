import random
# condition=False
# while not condition:
#     def guessed(guaesed_number,random_number):
#         if guaesed_number>random_number:
#             print("to high")
#         elif guaesed_number<random_number:
#             print("to low")
#         else:
#             print("you guessed correct number")
#             global condition
#             condition=True
#     # print("you have ")
#     guaesed_number=int(input("enter the number:"))
#     random_number=random.randint(0,51)
#     guessed(guaesed_number,random_number)
# Define the function outside the loop

def guessed(guaesed_number, random_number,attempt):
    if guaesed_number > random_number:
        print("too high\n")
        print("guess again")
        return attempt-1 
    
    elif guaesed_number < random_number:
        print("too low\n")
        print("guess again")
        return attempt-1
    
    else:
        print("you guessed the correct number")
        global condition
        condition = False  # You stop the game when guessed correctly
        return attempt

# Initialize variables
condition = True
EASY_LEVEL_ATTEMPT=10
HARD_LEVEL_ATTEMPT=5
def difficulty(level):
  if level=="easy":
      return EASY_LEVEL_ATTEMPT
  elif level=="hard":
      return HARD_LEVEL_ATTEMPT


 # Generate the random number once
print("let think number between 1 to 50.")
level=input("choose level of difficulty... type hard or easy:-").lower()
random_number = random.randint(0, 51) 
attempt=difficulty(level)
print(f"you have {attempt} to guees the remaining number")



# The loop continues until the user guesses correctly
while condition:
    try:
        
        guaesed_number = int(input("Enter the number: "))
        attempt=guessed(guaesed_number, random_number,attempt)  # Call the function in the loop
        if attempt==0 and condition:
            print("you run out of the attempts .Game over")
            break
    except ValueError:
        print("enter the valid input")
