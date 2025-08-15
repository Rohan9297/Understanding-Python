# here we use the count function effeciantly and also we use lower functiom
name1=input("entr the first name :").lower()
name2=input("enter the second name:").lower()#lower functio aat the end is used to convert the upper leter to lower letter 

combine_str=name1+name2

t = combine_str.count('t')
r = combine_str.count('r')
u = combine_str.count('u')
e = combine_str.count('e')
true = t+r+u+e #here the count funxtion is used to calcualte the letter in true word 
#and this uppe line add all letter  also in below  line is the same condition
l = combine_str.count('l')
o = combine_str.count('o')
v = combine_str.count('v')
e = combine_str.count('e')
love= l+o+v+e

love_score= int(str(true)+str(love))
#this two above string is added whith converting into int type due to conversion with int at if conditional statement 
print(love_score)
# if love_score<=90 or love_score>=10:
#     print(f"your love score is {love_score} and you perfectly made for each other")
# elif love_score<=50 and love_score>=40:
#     print(f"you love score is {love_score} and you are made for each other")
# else:
#     print(f"youe love score is {love_score}")