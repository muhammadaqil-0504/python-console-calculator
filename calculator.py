# Console Based Calculator App
# Built using Python Fundamentals

print("*******************************")
print("********  CALCULATOR  *********")
print("*******************************")


class Calculator:

   

    def calculate_sum(self, num):
        total = 0

        for i in num:
            total += i

        return total

    def calculate_difference(self, num):
        difference = num[0]

        for i in num[1:]:
            difference -= i

        return difference

    def calculate_product(self, num):
        product = 1

        for i in num:
            product *= i

        return product

    def calculate_quotient(self, a, b):
        return a / b

    def calculate_remainder(self, a, b):
        return a % b

    def calculate_floor_division(self, a, b):
        return a // b

    def calculate_average(self, num):
        total = 0

        for i in num:
            total += i

        return total / len(num)

    def calculate_power(self, a, b):
        return a ** b

    def calculate_square_root(self, a):
        import math
        return math.sqrt(a)

    def calculate_percentage(self, total, obtained):
        return obtained / total * 100

    def compare_numbers(self, a, b):
        if a > b:
            return f"{a} is greater than {b}"
        elif b > a:
            return f"{b} is greater than {a}"
        else:
            return f"{a} is equal to {b}"

    

    def get_numbers(self):
        while True:
            try:
                num = []

                n = int(input("Enter how many numbers you want to enter: "))

                if n <= 0:
                    print("Please enter a number greater than 0.")
                    continue

                for i in range(n):
                    number = int(input(f"Enter {i + 1} number: "))
                    num.append(number)

                return num

            except ValueError:
                print("Please enter numbers only.")

    def get_two_numbers(self):
        while True:
            try:
                a = int(input("Enter the first number: "))
                b = int(input("Enter the second number: "))

                return a, b

            except ValueError:
                print("Please enter numbers only.")

    def get_one_number(self):
        while True:
            try:
                a = int(input("Enter the number: "))
                return a

            except ValueError:
                print("Please enter a valid number.")

   

    def store_history(self, operation, result):

        with open("history.txt", "a") as file:
            file.write(f"{operation} = {result}\n")

    def show_history(self):

        try:
            with open("history.txt", "r") as file:
                history = file.read()

            print("\n******** CALCULATION HISTORY ********")

            if history == "":
                print("No calculation history found.")
            else:
                print(history)

        except FileNotFoundError:
            print("No calculation history found.")



c1 = Calculator()




while True:

    print("\n")
    print("***************")
    print("Working starts!!!!")
    print("***************")

    print("A . Add a list of numbers")
    print("B . Difference of list of numbers")
    print("C . Product of a list of numbers")
    print("D . Find Quotient of 2 numbers")
    print("E . Find Remainder of 2 numbers")
    print("F . Find Floor Division of 2 numbers")
    print("G . Find Average of list of numbers")
    print("H . Find Power of 2 numbers")
    print("I . Find Square Root of a number")
    print("J . Find Percentage")
    print("K . Compare 2 numbers")
    print("L . Show History")
    print("M . Exit")

    print("***************")

    choice = input("Enter your choice: ").lower()

   

    if choice == "a":

        num = c1.get_numbers()

        result = c1.calculate_sum(num)

        print(f"The sum of {num} is {result}")

        c1.store_history(
            f"Sum of {num}",
            result
        )

   

    elif choice == "b":

        num = c1.get_numbers()

        result = c1.calculate_difference(num)

        print(f"The difference of {num} is {result}")

        c1.store_history(
            f"Difference of {num}",
            result
        )

   

    elif choice == "c":

        num = c1.get_numbers()

        result = c1.calculate_product(num)

        print(f"The product of {num} is {result}")

        c1.store_history(
            f"Product of {num}",
            result
        )

    

    elif choice == "d":

        try:

            a, b = c1.get_two_numbers()

            result = c1.calculate_quotient(a, b)

            print(f"Quotient of {a} / {b} = {result}")

            c1.store_history(
                f"{a} / {b}",
                result
            )

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

   

    elif choice == "e":

        try:

            a, b = c1.get_two_numbers()

            result = c1.calculate_remainder(a, b)

            print(f"Remainder of {a} % {b} = {result}")

            c1.store_history(
                f"{a} % {b}",
                result
            )

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

   

    elif choice == "f":

        try:

            a, b = c1.get_two_numbers()

            result = c1.calculate_floor_division(a, b)

            print(f"Floor Division of {a} // {b} = {result}")

            c1.store_history(
                f"{a} // {b}",
                result
            )

        except ZeroDivisionError:
            print("Error: Cannot divide by zero.")

   

    elif choice == "g":

        num = c1.get_numbers()

        result = c1.calculate_average(num)

        print(f"The average of {num} is {result}")

        c1.store_history(
            f"Average of {num}",
            result
        )

    

    elif choice == "h":

        a, b = c1.get_two_numbers()

        result = c1.calculate_power(a, b)

        print(f"{a} raised to the power of {b} = {result}")

        c1.store_history(
            f"{a} ** {b}",
            result
        )

   

    elif choice == "i":

        try:

            a = c1.get_one_number()

            result = c1.calculate_square_root(a)

            print(f"Square root of {a} = {result}")

            c1.store_history(
                f"Square root of {a}",
                result
            )

        except ValueError:
            print("Error: Cannot find square root of a negative number.")

  

    elif choice == "j":

        try:

            total = int(input("Enter the total number: "))
            obtained = int(input("Enter the obtained number: "))

            result = c1.calculate_percentage(total, obtained)

            print(f"Percentage = {result}%")

            c1.store_history(
                f"Percentage ({obtained}/{total})",
                result
            )

        except ValueError:
            print("Please enter numbers only.")

        except ZeroDivisionError:
            print("Error: Total cannot be zero.")

   

    elif choice == "k":

        a, b = c1.get_two_numbers()

        result = c1.compare_numbers(a, b)

        print(result)

        c1.store_history(
            "Comparison",
            result
        )

   

    elif choice == "l":

        c1.show_history()

    

    elif choice == "m":

        print("Thank you for using the calculator!")
        print("Program ended.")
        break

   

    else:

        print("Invalid choice. Please select A to M.")

   

    if choice != "m":

        while True:

            again = input(
                "\nDo you want to make another calculation? (y/n): "
            ).lower()

            if again == "y":
                break

            elif again == "n":
                print("Thank you for using the calculator!")
                exit()

            else:
                print("Please enter only y or n.")