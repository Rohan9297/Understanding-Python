#For loop to calculate the value of an investment input an initial value of investment and annual
#interest and calculate the value of investment overtime
init_val=float(input("Enter the initial value:"))
ROI=float(input("Enter the rate of interst:"))
years=int(input("Enter the number of years:"))
fut_val=init_val
print("\t Year \t\t Value")
print("-------------------------------------")
for i in range(1,years+1):
    fut_val=fut_val*(1+ROI/100)

print("\t",i,"\t \t",fut_val)
