#Write an outer(a, b) function that returns an inner() function. Calling inner() returns the sum a + b.
def outer(a, b):
    def inner():
        return a + b
 
    return inner
 
 
# Main program
result = outer(10, 20)
 
print(result())
