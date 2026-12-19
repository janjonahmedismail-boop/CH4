#Write a function that prompts for a positive integer. Return the number if valid, or 0 if invalid. Let the main program print the error message when 0 is returned.
def get_positive_integer():
    num = input("Enter a positive integer: ")
 
    try:
        num = int(num)
        if num > 0:
            return num
        else:
            return 0
    except ValueError:
        return 0
 
 
# Main program
number = get_positive_integer()
 
if number == 0:
    print("Error: Invalid positive integer!")
else:
    print("Valid number:", number)
