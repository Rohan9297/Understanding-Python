# file handling :-
# 1) files is a sequance of byte where we can store the data in permanent disk or it is named memory location where is used to store the data 

# types of file :-
# 1) text file:-1)text file contain the human readable text i.e it caontain the charaxter , integer , symbol .
#               2) it has the extension like .txt,,csv, .py 

# 2) binary file :- those file which is not redable by human ,this are used to store the images , audio , zip file , compress file , videos.excutable file

# operation on file := 1--> open  2--> read  3--> write  4--> close 

# open:- 
#        1-->syntax   file_object=(filename,MODE) ( mode :- read write , append , rw , wr, read and append)


f=open("PS C:\Users\rohan\OneDrive\Desktop\coding\python\object_oriented_programing\demo.txt","r")
print(f.read())