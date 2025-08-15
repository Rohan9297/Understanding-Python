def get_fact(n):
    result=1
    if n>1:
        for i in range(1,n+1):
            result=result*i
        return result
    else:
        return 'n has to be positive'

print("Factorial of number is:",get_fact(5))
