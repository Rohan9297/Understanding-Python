#list comprehension;-

def have_common_number(divisible_by_4,divisible_by_6):
    for item in divisible_by_4:
        if item in divisible_by_6:
            return True
        
    return False    
divisible_by_4=[num for num in range(1,2) if num%11==0 ]
print(divisible_by_4)

divisible_by_6=[num for num in range(1,2) if num%13==0 ]
print(divisible_by_6)

result=have_common_number(divisible_by_4,divisible_by_6)
print(result)