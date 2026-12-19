#Write a custom sum function that accepts any number of positional numeric arguments (*args) and returns their total.
def custom_sum(*args):
    total = 0
 
    for num in args:
        total += num
 
    return total
 
 
# Main program
print(custom_sum(10, 20, 30))
print(custom_sum(5, 10))
print(custom_sum(1, 2, 3, 4, 5))
print(custom_sum())
