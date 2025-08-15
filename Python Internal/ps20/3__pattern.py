# Number of rows for the pattern
n = 4

# Loop through each row
for i in range(1, n + 1):
    # Print spaces followed by '1's
    print(" " * (n - i) + "1" * i)
