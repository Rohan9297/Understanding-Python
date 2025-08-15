# write a python progarme using for loop to calcualte the value of an investment .input an initial 2 value of investment and annual interest ,and calculate the value of investeemnt over time
investment_amount=int(input("enter the amount : "))

anual_interets_rate=float(input("enter the investment rate:"))

years=int(input("how many year you have to be investing your money"))

for year in range(years+1):

    total=investment_amount*(1+(anual_interets_rate/100)**year)

print(f"Year {years}: {total:.2f}")