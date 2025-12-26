# consists of length, width and height.
# each present is a rectangle.

# Objective: find the surface area of the 
# box with the followinf equasion: 2*l*w + 2*w*h + 2*h*l.
#
# example: 2x3x4 => l,w,h.
# 2*6 + 2*12 + 2*8 = 52 and 2*3 = 6
# result: 52+6=58.
#
# we can try solve this by first reading from the text file
# line by line and input the data from the lines into the
# corresponding length, width and height. Using the foruma we can
# caculate that number, store it into a value, multiply the 
# first two numbers, store then and add them between the 
# two stored values.
#
surface = 0
slack_total = 0
surface_total = 0
total_frib = 0
surface_list = []
slack_list = []
frib_list = []
frib_bow_list = []
frib_list_total = 0
frib_bow_list_total = 0
total = 0

with open("2.txt", "r") as file:
    for line in file:
        line = line.strip()
        nums = line.split("x") # strips x from the lines
        nums = list(map(int, nums)) # converts to int.

        a = 2 * nums[0] * nums[1]
        b = 2 * nums[1] * nums[2]
        c = 2 * nums[2] * nums[0]
        d = nums[0] * nums[1]
        e = nums[1] * nums[2]
        f = nums[2] * nums[0]

        slack = min(d, e, f)

        numbers = [nums[0], nums[1], nums[2]]
        smallest_nr1 = min(numbers)
        numbers.remove(smallest_nr1)
        smallest_nr2 = min(numbers)

        frib = (2 * smallest_nr1) + (2 * smallest_nr2)
        frib_bow = nums[0] * nums[1] * nums[2]

        surface = a + b + c

        surface_list.append(surface)
        slack_list.append(slack)
        frib_list.append(frib)
        frib_bow_list.append(frib_bow)

    surface_total = sum(surface_list)
    slack_total = sum(slack_list)
    frib_list_total = sum(frib_list)
    frib_bow_list_total = sum(frib_bow_list)



    total = surface_total + slack_total
    total_frib = frib_list_total + frib_bow_list_total
    print("the first asnwer is: ", total)
    print("the second answer is: ", total_frib)

