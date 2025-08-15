# write the programe reads the word and disaplay total number of vowels in sentacess:
word="rohan"
vowels=['a','e','i','o','u']
count=0
for char in word:
    if char in vowels:
        count+=1
print("total number of vowels on word is:",count)
