positive_sum = 0
positive_count = 0
negative_sum = 0
negative_count = 0

while True:
    num = float(input("Enter a number (or -1 to stop): "))
    if num == -1:
        break
    elif num > 0:
        positive_sum += num
        positive_count += 1
    else:
        negative_sum += num
        negative_count += 1

if positive_count > 0:
    print(f"Average of positive numbers: {positive_sum / positive_count}")
else:
    print("No positive numbers entered.")

if negative_count > 0:
    print(f"Average of negative numbers: {negative_sum / negative_count}")
else:
    print("No negative numbers entered.")
