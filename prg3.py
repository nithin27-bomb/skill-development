def great(name):
    return f"hello,{name}!"

print(great("nithin"))

def power(base,exp=2):
    return base**exp

print(power(3))
print(power(3,3))

def get_highest(numbers):
    highest=numbers[0]
    for n in numbers:
        if n>highest:
            highest=n
    return highest

print(get_highest([4,7,2,9,1]))