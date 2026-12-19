#Write and test a function that takes a number and a dictionary, and adds that number to every value inside the dictionary in place (assume all values are numbers).
def add_to_values(num, d):
    for key in d:
        d[key] += num

data = {"x": 1, "y": 2, "z": 3}
add_to_values(10, data)
print(data)
