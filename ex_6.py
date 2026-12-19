#Write a function that receives a list as its only parameter and returns a NEW list containing only the positive numbers (> 0).
def positive_numbers(numbers):
    positives = []
 
    for num in numbers:
        if num > 0:
            positives.append(num)
 
    return positives
 
 
# Main program
numbers = [5, -3, 0, 8, -2, 10]
 
result = positive_numbers(numbers)
 
print(result)
