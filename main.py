# importing modules
import addition
import subtraction
import multification
import division
import modulusDivision

operations = (
    "1. Addition",
    "2. Subtraction",
    "3. Multiplication",
    "4. Division",
    "5. Modulus Division"
)

# main function
if __name__ == "__main__":
    print("==== Simple Calculator ====\n")

    print("Select an operation:")
    for op in operations:
        print(op)

    choice = int(input("\nEnter your choice (1-5): "))

    if choice == 1:
        print("\nYou chose Addition")
        a, b = map(int, input("Enter two numbers separated by space: ").split())
        res = addition.add(a, b)
        print("Result:", res)

    elif choice == 2:
        print("\nYou chose Subtraction")
        a, b = map(int, input("Enter two numbers separated by space: ").split())
        res = subtraction.sub(a, b)
        print("Result:", res)

    elif choice == 3:
        print("\nYou chose Multiplication")
        a, b = map(int, input("Enter two numbers separated by space: ").split())
        res = multiflication.mul(a, b)
        print("Result:", res)

    elif choice == 4:
        print("\nYou chose Division")
        a, b = map(int, input("Enter two numbers separated by space: ").split())
        res = division.div(a, b)
        print("Result:", res)

    elif choice == 5:
        print("\nYou chose Modulus Division")
        a, b = map(int, input("Enter two numbers separated by space: ").split())
        res = modulusDivision.mod(a, b)
        print("Result:", res)

    else:
        print("\nInvalid choice! Please select a number between 1 and 5.")