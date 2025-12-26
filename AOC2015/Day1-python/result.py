total1 = 0
total2 = 0

with open("1.txt", "r") as file:
    content = file.read()
    char_count = len(content)

    for char in content:
        if char == '(':
            total1 += 1
        elif char == ')':
            total1 -= 1
    print("first answer is:", total1)

    while total2 != -1:
        for char in content:
            if char == '(':
                total2 += 1 # increments by 1.
            elif char == ')':
                total2 -= 1 # decrements by 1.
            char_count -= 1
            if total2 == -1:
                print("the second answer is: ", len(content) - char_count)
                break


