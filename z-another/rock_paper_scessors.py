#rock paper scessors
import random
usre_choice=int(input("enter the choice bet (0,1 and 2)"))
if usre_choice>=3 or usre_choice<0:
    print("envalid choice")
else:

#usre_choice=random.randint(0,2)
    computr_choice=random.randint(0,2)
    print(f"computer choice is {computr_choice}")
#Here in game the 
# 0=rock
#1=paper
# 2=scissors
    if computr_choice==usre_choice:
      print("it's an draw")
    

      print("*** winner is the***\n")
      if usre_choice==0 and computr_choice==1:
         print(" computer win:")
      elif usre_choice==0 and computr_choice==2:
          print(" user win :")
      elif usre_choice==1 and computr_choice==0:
         print(" user win :")

      elif usre_choice==1 and computr_choice==2:
         print(" computer  win :")

      elif usre_choice==2 and computr_choice==0:
         print("computer win :")
      elif usre_choice==2 and computr_choice==1:
         print("user win")


      elif usre_choice>computr_choice:
         print("user win")
      elif usre_choice<computr_choice:
         print("computer win ")
    else:
        print("you have enter the wrong choice you lose")