import random
import string

def generate_password(length):
    """Generates a random password of the specified length."""
    #Define the characters to be used in the password
    characters = string.ascii_letters + string.digits + string.punctuation
    
    #a random password using random.choice
    password = "".join(random.choice(characters) for _ in range(length))
    return password

def main():
    print("Welcome to the Password Generator!")
    print("-" * 35)
    
    while True:
        try:
            
            user_input = input("Enter the desired length for your password (or type 'exit' to quit): ")
            
            if user_input.lower() == 'exit':
                print("Exiting...")
                break
                
            length = int(user_input)
            
            if length <= 0:
                print("Error: Password length must be greater than 0.\n")
                continue
                
            # Generate the password
            password = generate_password(length)
            
            # Display the generated password
            print(f"\nYour generated password is: {password}\n")
            
        except ValueError:
            print("Error: Invalid input. Please enter a valid number.\n")

if __name__ == "__main__":
    main()
