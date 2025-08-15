positive_count = 0
negative_count = 0
positive_list=[]
negative_list=[]
while True:
    num = int(input("Enter a number (-1 to stop): "))
    if num == -1:
        break
    elif num > 0:
        positive_count += 1
        positive_list.append(num)
    elif num < 0:
        negative_count += 1
        negative_list.append(num)

print("Positive numbers entered:", positive_count)
print("Negative numbers entered:", negative_count)
print(f"average is:{(sum(negative_list))/negative_count}")
print(f" average is:{sum(positive_list)/positive_count}")
