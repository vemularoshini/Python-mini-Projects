import random

import string

pass_len = 12
password = " "
charvalue = string.ascii_letters + string.digits + string.punctuation

for i in range(pass_len):
    password += random.choice(charvalue)

print("your random password is : ", password)    