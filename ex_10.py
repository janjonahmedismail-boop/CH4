#Rewrite Ex 8 or Ex 9 so the returned inner function is written as a one-line lambda expression!
def outer(a, b):
    return lambda: a + b
  
adder = outer(3, 5)
print(adder())  

def outer():
    return lambda a, b: a + b
  
adder = outer()
print(adder(3, 5))  
