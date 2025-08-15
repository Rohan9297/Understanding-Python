def main_function(x):
    def nested_function(y):
        return x+y
    return nested_function
add=main_function(10)
print(add(3))
    
    