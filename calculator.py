import sys


def add(a,b):
    return a + b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b
    
def div(a,b):
    return a/b

def main():
    try:
        choice = sys.argv[1].lower()
        a = int(sys.argv[2])
        b = int(sys.argv[3])
        if choice == "add":
            print(add(a, b))
        elif choice == "sub":
            print(sub(a, b))
        elif choice == "mul":
            print(mul(a, b))
        elif choice == "div":
            print(div(a, b))
    except (IndexError, ValueError):
        print("Invalid operation. Please choose from add, sub, mul, or div.")

if __name__ == "__main__":
    main()

