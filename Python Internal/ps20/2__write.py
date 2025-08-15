message = "This is a message written to File.txt\n"
with open("File.txt", "w") as file:
    for char in message:
        file.write(char)
