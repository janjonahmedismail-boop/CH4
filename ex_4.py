#Upgrade Exercise 3 so the function returns a 2-item tuple: (total_sum, average) of all arguments passed.
def custom_sum(*args):
    total = 0
 
    for num in args:
        total += num
 
    if len(args) > 0:
        average = total / len(args)
    else:
        average = 0
 
    return (total, average)
 
 
# Main program
print(custom_sum(10, 20, 30))
print(custom_sum(5, 10))
print(custom_sum(1, 2, 3, 4, 5))
print(custom_sum())
