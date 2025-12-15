total = 0

with open("1.txt", "r") as file:
    content = file.read()
    char_count = len(content)
    while total != -1:
        for char in content:
            if char == '(':
                total += 1 #increment by 1.
            elif char == ')':
                total -= 1 #decrement by 1.
            char_count -= 1
            if total == -1:
                print(len(content) - char_count)
                break
    # when we reach floor -1 we stop and print the entire text file to the terminal to where it stopped.