#Write a function that takes a collection of strings and returns the length of the longest string. Use that width to print all strings right-justified (.rjust()).
def longest_length(strings):
    longest = 0
 
    for word in strings:
        if len(word) > longest:
            longest = len(word)
 
    return longest
 
 
# Main program
words = ["cat", "elephant", "dog", "butterfly", "lion"]
 
width = longest_length(words)
 
for word in words:
    print(word.rjust(width))
