#demonstrate the variou string function and operaation 

string="NEVER GIVE UP"
lenght=len(string)
print(f"lenght ofthe string is: ",lenght)

#joint hte string's

separated_word=["rohan ","namdev ","kolekar "]
#joined_string="".join(separated_word)
# there are four method to join string 
joined_string=f"{''.join(separated_word)}"
print(joined_string)

# split string concept:
split_string= string.split()
print(split_string)


# epalce the string 
string="NEVER GIVE UP"
replace_=string.replace("NEVER"," ")
print(replace_)

# to determine the count of the word in string
count_of=string.count("E")
print(count_of)

# find the index of the substring
index_location=string.index("GIVE")
print(index_location)

# chsngging cases 
string="NEVER GIVE UP"

upper_case=string.upper()
lower_case=string.lower()
title_case=string.title()
capitalise_case=string.capitalize()
print(upper_case)
print(lower_case)
print(title_case)
print(capitalise_case)

