# Global variable
x = 10

def demo_local_global():
    # Local variable
    y = 5
    
    # Using global variable
    global x
    x = 20  # Changing global variable
    
    print(f"Local variable y: {y}")
    print(f"Global variable x (inside function): {x}")

# Calling the function
demo_local_global()

# Accessing global variable after modification
print(f"Global variable x (after modification): {x}")
