import art
print(art.logo)

def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply (n1, n2):
    return n1 * n2

def divide (n1, n2):
    return n1 / n2

dictionary = {
    "key1":"+",
    "Key2":"-",
    "Key3":"*",
    "Key4":"/",
}

#All conditions with returns:
def all_cond_result():
    if operation_choice == "+":
        return add(n1, n2)
    elif operation_choice == "-":
        return subtract(n1, n2)
    elif operation_choice == "*":
        return multiply(n1, n2)
    elif operation_choice == "/":
        return divide(n1, n2)
    else:
        print("Sorry, this operation is not available.")