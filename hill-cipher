import math

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
PADDING_LETTER = "X"

# 2x2 key matrix
KEY = [
    [3, 3],
    [2, 5],
]


def determinant(matrix):
    """Determinant of a 2x2 matrix."""
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def modular_inverse(number, mod=26):
    """Multiplicative inverse of number modulo mod (None if it does not exist)."""
    for i in range(1, mod):
        if (number * i) % mod == 1:
            return i
    return None


def validate_key(key):
    """The key is valid only if gcd(det, 26) == 1."""
    if math.gcd(determinant(key), 26) != 1:
        raise ValueError("The key matrix has no inverse modulo 26!")


def clean_text(text):
    """Convert to uppercase and keep only letters A-Z of the English alphabet."""
    text = text.upper()
    return "".join(ch for ch in text if ch in ALPHABET)


def text_to_numbers(text):
    return [ALPHABET.index(ch) for ch in text]


def numbers_to_text(numbers):
    return "".join(ALPHABET[n % 26] for n in numbers)


def multiply_blocks(numbers, matrix):
    """Split numbers into blocks of 2 and multiply each by the matrix (mod 26)."""
    result = []
    for i in range(0, len(numbers), 2):
        x, y = numbers[i], numbers[i + 1]
        result.append((matrix[0][0] * x + matrix[0][1] * y) % 26)
        result.append((matrix[1][0] * x + matrix[1][1] * y) % 26)
    return result


def encrypt(plaintext, key):
    validate_key(key)
    numbers = text_to_numbers(plaintext)

    # Pad with X if the number of letters is odd
    if len(numbers) % 2 != 0:
        numbers.append(ALPHABET.index(PADDING_LETTER))

    return numbers_to_text(multiply_blocks(numbers, key))


def decrypt(ciphertext, key):
    validate_key(key)
    if len(ciphertext) % 2 != 0:
        raise ValueError("Ciphertext length must be even!")

    det_inverse = modular_inverse(determinant(key) % 26)

    # Adjugate matrix
    adjugate = [
        [key[1][1], -key[0][1]],
        [-key[1][0], key[0][0]],
    ]

    # Inverse key matrix modulo 26
    inverse_key = [[(det_inverse * element) % 26 for element in row]
                   for row in adjugate]

    return numbers_to_text(multiply_blocks(text_to_numbers(ciphertext), inverse_key))


if __name__ == "__main__":
    raw_text = input("Enter the text to encrypt: ")
    text = clean_text(raw_text)

    if not text:
        print("Please enter a valid text (letters A-Z only).")
    else:
        if len(text) != len([c for c in raw_text if not c.isspace()]):
            print("Note: characters outside the English alphabet were removed.")

        ciphertext = encrypt(text, KEY)
        decrypted = decrypt(ciphertext, KEY)

        print("Cleaned text   :", text)
        print("Encrypted text :", ciphertext)
        print("Decrypted text :", decrypted)
