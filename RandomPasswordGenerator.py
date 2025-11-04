import random
import string

pass_len = 25
keys = string.ascii_letters + string.digits + string.punctuation

## list comprehension
password = "".join([random.choice(keys) for i in range(pass_len)])


# password = ""
# for i in range(pass_len):
#     password += random.choice(keys)

print("Your random password is : ", password)
