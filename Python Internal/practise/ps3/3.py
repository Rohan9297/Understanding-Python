marks = {
    "Jethalal": 100,
    "Roshansingh": 200,
    "Atmaraam Tukaram Bhide": 300,
    "Popatlaal": 400,
    "List": [1, 2, 3, 4, "hello"],
    0 : "hey",
}

#printing the marks ;
print("Dctionary Items: ", marks);

#printing the items of the dictionary.
print("\n\n#printing the items of the dictionary.\n")
print(marks.items());

#getting the value using get
print("\n\n#getting the value using get")
print("Atmaram Tukaram Bhide: ", marks.get("Atmaraam Tukaram Bhide"))

#updating the value of any key in the dictionary: 
print("\n\n#updating the value of any key in the dictionary: \n");
marks.update({"Jethalal": 50, "Roshansingh": 60});
print("\n", marks);

#printing the length of the dictionary
print("The length of the dictionary is: ", len(marks))

