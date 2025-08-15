def sumOfevenNumber(num):
    total_sum=0
    while num>=1:
            if num%2==0:
                total_sum+=num
            else:
                pass
    num-=1          
    return total_sum
       
print(sumOfevenNumber(100))