import random
import string

otp = ''.join(random.choice(string.digits) for _ in range(6))

print("OTP:", otp)