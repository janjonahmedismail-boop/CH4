#Write positive(*args, num=0) that returns how many values in *args are strictly greater than num (e.g., positive(5, -10, 10, -20, 30, num=0) → 3).
def positive(*args, num=0):
    count = 0
 
    for value in args:
        if value > num:
            count += 1
 
    return count
 
 
# Main program
print(positive(5, -10, 10, -20, 30, num=0))
print(positive(5, 10, 15, 20, num=10))
print(positive(-5, -2, 0, 3, num=-3))
