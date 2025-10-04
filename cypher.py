def caesar_cipher(text, shift, mode):
    """
    Encrypts or decrypts a message using the Caesar cipher.

    Args:
        text (str): The input message to process.
        shift (int): The number of positions to shift letters.
        mode (str): 'encrypt' or 'decrypt'.

    Returns:
        str: The processed (encrypted or decrypted) message.
    """
    result = ""
    
    if mode == 'decrypt':
        shift = -shift

    for char in text:
        if char.isalpha():  # Check if the character is a letter
            start = ord('a') if char.islower() else ord('A')
            # Calculate the shifted position
            shifted_pos = (ord(char) - start + shift) % 26
            # Convert back to a character
            result += chr(start + shifted_pos)
        else:
            # If it's not a letter (e.g., space, punctuation), keep it as is
            result += char
            
    return result

# --- Main part of the program to interact with the user ---
if __name__ == "__main__":
    while True:
        print("\n--- Caesar Cipher Program ---")
        choice = input("Do you want to (e)ncrypt or (d)ecrypt? (q to quit): ").lower()

        if choice == 'q':
            print("Goodbye!")
            break
        
        if choice not in ['e', 'd']:
            print("Invalid choice. Please enter 'e' or 'd'.")
            continue

        try:
            message = input("Enter your message: ")
            shift_value = int(input("Enter the shift value (a number): "))
        except ValueError:
            print("Invalid shift value. Please enter a whole number.")
            continue

        if choice == 'e':
            encrypted_message = caesar_cipher(message, shift_value, 'encrypt')
            print(f"\nEncrypted Message: {encrypted_message}")
        elif choice == 'd':
            decrypted_message = caesar_cipher(message, shift_value, 'decrypt')
            print(f"\nDecrypted Message: {decrypted_message}")