name = input("Enter the string: ");

#format
print(f"Hello my name is {name}");

#split
splited = "Pratik, Prasad, Pankaj, Pranav";
names = splited.split(", ")
print("String without split: ", splited)
print("String after split: ", names); 

#join
getName = names
jointString = ", ".join(getName);
print(jointString);

#replace
text = "I like music"
print("Before replace: ", text);
replacedText = text.replace("music", "video game")
print("After replace: ", replacedText);

#find
text = "Hello world, My name is Pratik"
getIt = text.find("Pratik");
print("The Index of Pratik is: ", getIt);

#slicing
text = "Tatya"
print(text[0:3]);
print(text[0:5:2])  #slicing with jump

#capiitalize
forCapitalization = "warana"
print(forCapitalization.capitalize());

#endswith
testIt = "Hey This is Python"
print("Given string ends with 'Python':", testIt.endswith("Python"))