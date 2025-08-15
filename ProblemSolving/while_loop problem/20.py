# write the programe that count the all white spaces are present

text="""Mix the milk with the yeast, sugar, eggs.<br></li>
    <li>Melt the butter and add to the mixture.<br></li>
    <li>Add in the flour and mix until combined into a dough.<br></li>
    <li>Knead the dough for 10 minuites. <br></li>
    <li>Transfer the dough into a large bowl and cover with plastic wrap. Leave it somewhere to rise for 2 hours.<br></li>
    <li>After the dough has doubled in size, roll it out into a large rectangle. <br></li>
    <li>Melt the butter for the filling and mix in the sugar and cinnamon.<br></li>
    <li>Spread the filling onto the dough then roll the dough into a swiss roll. <br>  </li>
    <li>Cut the roll into 3cm sections and place flat into a baking tray.<br> </li>
    <li>Pre-heat the oven to 350F or 180C, then bake 
"""
count=0
for white_spaces in text:
    if white_spaces==" ":
        count=count+1
print(count)

# also we can read the white spces by count inbulit function in python

total_whitespaces=text.count(" ")
print(total_whitespaces)