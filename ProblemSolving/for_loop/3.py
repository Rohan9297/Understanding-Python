class Solution:
    def isPalindrome(self, x: int):
        empty=[]
        for i in str(x):
            empty.append(i)
        print(empty)
        j=(len(empty)-1)
        for i in range(j):    
            if empty[i]==empty[j]:
                i+=1
                j-=1
                return True
            else:
                return False    



solution=Solution()
print(solution.isPalindrome(121))      