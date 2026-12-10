import sys
import traceback

def hello(text):
    print(f"Hello, {text}!")

def to_number(text):
    try:
        return float(text)
    except ValueError as e:
        return None

def dev_0(x):
    print(x/0)

def main():
    text = input("Your Text Input :")
    hello(text)
    # # Uncommenting the code below causes an error!!
    #
    # x = to_number(input("Your Number Input :"))
    # dev_0(x)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nUser Interrupt!")
        sys.exit(130)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)
        
