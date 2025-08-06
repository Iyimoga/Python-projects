# Importing Libraries
import random  # provides function that generate random values
import string  # Gives access to ready-made strings(letters, digits, and symbols)

# String Manipulation
def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    
    # Randomization
    password = "".join(random.choices(characters, k=length)) # using "random.sample" is limited(94 characters)
    return password

if __name__ == "__main__":
    try:
        # Collect user inputs
        desired_length = int(input("Enter the desired password length: "))
        
        # loop
        if desired_length <= 0:
            print("password length must be a positive number.")
        else:
            new_password = generate_password(desired_length)
            print(f"Generated password: {new_password}")
    except ValueError:
        print("Invalid input. Please enter a number for the password length.")
        
    # "join()" stitches characters into single password.