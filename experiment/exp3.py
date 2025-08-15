# write a programe to read the numebers until -1 is encounterd find the average of the positive numbe and negative numberenter by the user:

positive_sum=0
neagative_sum=0
positive_count=0
neagative_count=0
count=False
while not count:
    user_input=int(input("enter the any integer :"))
    if user_input==-1:
        count=True
    elif user_input>0:
        positive_sum=positive_sum+user_input
        positive_count+=1
        print(f"total sum of the all positive number is {positive_sum}")
        print(f"average of the positive number is {round(positive_sum/positive_count)}")
    elif user_input<0:
        neagative_sum=neagative_sum+user_input
        neagative_count+=1
        print(f" total sum of the negative number is {neagative_sum}")
        print(f"averaage of the negative number is {neagative_sum/neagative_count}")
    else :
        print("you enter the invalid operation due to this it give the error")





# write a python progarme using for loop to calcualte the value of an investment .input an initial 2 value of investment and annual interest ,and calculate the value of investeemnt over time
