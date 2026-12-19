#Write and test a function that takes two lists as parameters and returns a new list containing only the elements that are common to both lists.
def find_common(a, b):
    res = []
    for x in a:
        if x in b and x not in res:
            res.append(x)
    return res

# Test
l1 = [1, 2, 3, 4]
l2 = [3, 4, 5, 6]
print(find_common(l1, l2))
