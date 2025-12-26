# OBJECTIVE:
# we are given the key "bgvyzdsv" we need to add to this number everytime
# till we get a md5 hash starting with 5 zeroes and the string + the integar value will be our answer.

import hashlib

my_string = "bgvyzdsv"
ex_string = "abcdef609043"
i = 1
res1 = ""
res2 = ""

def get_chars5(my_string):
    string = my_string.encode('utf-8')
    hash = hashlib.md5(string).hexdigest()
    return hash[:5]

def get_chars6(my_string):
    string2 = my_string.encode('utf-8')
    hash2 = hashlib.md5(string2).hexdigest()
    return hash2[:6]


while res1 != "00000":
    mod1 = my_string + str(i)
    res1 = get_chars5(mod1)
    if res1 == "00000":
        print("the first result is: ", mod1)
        break
    i += 1

while res2 != "000000":
    mod2 = my_string + str(i)
    res2 = get_chars6(mod2)
    if res2 == "000000":
        print("the second answer is: ", mod2)
        break
    i += 1
