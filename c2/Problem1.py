#To read the number until -1 is encountered find the average of positive numbers
#and negative numbers enetered by the user
neg_count=0
neg_s=0
pos_count=0
pos_s=0
num=int(input("Enter the number:"))
while(num!=-1):
    if(num<0):
        neg_count=neg_count+1
        neg_s=neg_s+num
    else:
        pos_count=pos_count+1
        pos_s=pos_s+num
    num=int(input("Enter the number:"))
neg_avg=float(neg_s/neg_count)
pos_avg=float(pos_s/pos_count)

print("The average of negative numbers is:",neg_avg)
print("The average of negative numbers is:",pos_avg)
