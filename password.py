import random
import string

length = random.randint(8, 12)   # Random length between 8 and 12

password = [
    random.choice(string.ascii_uppercase),
    random.choice(string.ascii_lowercase),
    random.choice(string.digits),
    random.choice(string.punctuation)
]

characters = string.ascii_letters + string.digits + string.punctuation

for _ in range(length - 4):
    password.append(random.choice(characters))

random.shuffle(password)

print("Password:", ''.join(password))
print("Length:", length)