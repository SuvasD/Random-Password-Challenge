import random
import string
length = int(input("Enter password length: "))
chars = string.ascii_lowercase + string.ascii_uppercase + string.digits
password = ''.join(random.choice(chars) for _ in range(length))
password_list = list(password)         
random.shuffle(password_list)           
shuffled_password = ''.join(password_list)  
print("Generated password:", shuffled_password)
