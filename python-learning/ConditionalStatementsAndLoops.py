x = 2
if x > 0:
    print("x is positive")

elif x == 0:
    print("x is zero")
else:
    print("x is negative or zero")

def is_positive(num):
    if num > 0:
        print(num, " is positive: ")
        return True
    elif num == 0:
        print(num, " is zero: ")
        return False
    else:
        print(num, " is negative: ")
        return False

is_positive(10)
is_positive(-10)


names = ["Alice", "Bob", "Charlie", "David"]

for name in names:
    print(name)

for i in range(10):
    print(i)


def http_error(code):
    match code:
        case 400:
            return "Bad Request"
        case 404:
            return "Not Found"
        case 500:
            return "Internal Server Error"
        case _:
            return "Something went wrong"


print(http_error(400))
print(http_error(404))
print(http_error(500))
print(http_error(4040))
