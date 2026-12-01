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

n1 = int(input("What's the first number?: "))
c = ""
while c != 0:
    print("+\n-\n*\n/")
    operation_choice = input("Pick an operation: ")
    n2 = int(input("What's the next number?: "))
    for i in dictionary:
        if dictionary[i] == operation_choice:
            a = operation_choice
    user_to_continue_choice = input(f"{n1} {a} {n2} = {all_cond_result()}\nType 'y' to continue calculating with {all_cond_result()}, or type 'n' to start a new calculation: ")
    if user_to_continue_choice == "y":
        n1 = all_cond_result()
    else:
        n1 = int(input("What's the first number?: "))
