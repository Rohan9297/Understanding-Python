#eroor eception error 
# exeption is "अपवाद"
try:
    a=5/0
except ZeroDivisionError as e:
    print(e)


class ValueTOHighError(Exception):
    pass


class small(Exception):
    def __init__(self, message, value) -> None:
         self.message=message
         self.value=value

def test_value(x):
    if x>100:
        raise ValueTOHighError("vallue is to high")
    if x<200:
        raise small("value is to small",x)

try:
    test_value(70)
    
except ValueTOHighError as e:
    print(e)
except small as e:
    print(e.message,e.value)