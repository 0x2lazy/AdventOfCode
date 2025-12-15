total = 0

with open("1.txt", "r") as file:
    content = file.read()
    for char in content:
            if char == '(':
                total += 1 #increment by 1.
            elif char == ')':
                total -= 1 #decrement by 1.
    print(total)        
# I was correct! the number is 138.
