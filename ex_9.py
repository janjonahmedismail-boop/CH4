#Rewrite Ex 8 so outer() takes NO parameters, and the returned inner(a, b) function takes the two integers and returns their sum.
def outer():
    def inner(a, b):
        return a + b
 
    return inner
 
 
# Main program
result = outer()
 
print(result(10, 20))
