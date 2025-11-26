"""
This program encodes secret messages using a Caesar cipher with a fixed shift of 15.
It preserves case sensitivity and leaves spaces/punctuation unchanged.

"""

def encode_character(char, shift=15):
    """
    Encodes a single character using Caesar cipher logic.
    
    Parameters:
        char (str): A single character to encode.
        shift (int): Number of positions to shift in the alphabet (default is 15).
    
    Returns:
        str: Encoded character.
    """
    if char.isalpha():
        # Preserve case (uppercase or lowercase)
        ascii_offset = ord('A') if char.isupper() else ord('a')
        # Shift character within alphabet range (0–25)
        new_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
        return new_char
    else:
        # Leave non-alphabetical characters unchanged (e.g., spaces, punctuation, digits)
        return char


def encode_message(message, shift=15):
    """
    Encodes a full message using Caesar cipher.
    
    Parameters:
        message (str): The message to encode.
        shift (int): Number of positions to shift in the alphabet (default is 15).
    
    Returns:
        str: Encoded message.
    """
    encoded = ''.join(encode_character(char, shift) for char in message)
    return encoded


# ---------------- Main Program ---------------- #
if __name__ == "__main__":
    print("=== Caesar Cipher Encoder (Shift of 15) ===")
    user_message = input("Enter a message to encode: ")
    encoded_message = encode_message(user_message)
    
    print("\nYour encoded message is:")
    print("------------------------------------------")
    print(encoded_message)
    print("------------------------------------------")