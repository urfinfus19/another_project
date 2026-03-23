#main.py

print("Welcome to my calculator")

def add(a, b):
    return a + b

def subtract(a, b): # <-new_function
    return a - b

if __name__ == "__main":
    print(f"2 + 2 = {add(2, 2)}")
    print(f"10 - 3 = {subtract(10, 3)}") # <- New_string


