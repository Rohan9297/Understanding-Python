import random

class LowNumberException(Exception):
    pass
try:
    rand_num = round(random.uniform(0, 1), 2)
    if rand_num < 0.1:
        raise LowNumberException(f"Generated number {rand_num} is below 0.1")
    else:
        print("Generated number:", rand_num)
except LowNumberException as e:
    print("Error : ",e)