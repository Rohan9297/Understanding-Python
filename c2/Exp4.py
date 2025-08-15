#Demonstration of all string functions
def string_functions_demo():
    s = "Hello World!Hello Python!"

    # join()
    words = ["Hey,", "Tanvi","is", "here"]
    print("join():", " ".join(words))

    # split()
    print("split():", s.split())

    # replace()
    print("replace():", s.replace("World", "Universe"))

    # count()
    print("count():", s.count("Python"))

    # index()
    try:
        print("index():", s.index("Python"))
    except ValueError:
        print("index(): Substring not found")

    # find()
    print("find():", s.find("World"))

    # String slicing
    print("slice():", s[7:10])

    # String operations
    print("Concatenation:", "Python" + " is awesome!")
    print("Repetition:", "Wow! " * 2)

    # Changing case
    print("upper():", s.upper())
    print("lower():", s.lower())
    print("title():", s.title())

if __name__ == "__main__":
    string_functions_demo()
