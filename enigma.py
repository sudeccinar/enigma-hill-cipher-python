import string

ALPHABET = string.ascii_uppercase

# Rotor wirings and notch letters (historical Enigma I rotors)
ROTOR_I = ("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q")
ROTOR_II = ("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E")
ROTOR_III = ("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V")

# Reflector B
REFLECTOR = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


class Rotor:
    def __init__(self, wiring, notch, position="A"):
        self.wiring = wiring
        self.notch = ALPHABET.index(notch)
        self.position = ALPHABET.index(position)

    def at_notch(self):
        return self.position == self.notch

    def rotate(self):
        self.position = (self.position + 1) % 26

    def forward(self, letter):
        index = (ALPHABET.index(letter) + self.position) % 26
        encrypted = self.wiring[index]
        return ALPHABET[(ALPHABET.index(encrypted) - self.position) % 26]

    def backward(self, letter):
        index = (ALPHABET.index(letter) + self.position) % 26
        contact = self.wiring.index(ALPHABET[index])
        return ALPHABET[(contact - self.position) % 26]


class Plugboard:
    def __init__(self, pairs=()):
        self.mapping = {}
        for a, b in pairs:
            a, b = a.upper(), b.upper()
            if a == b or a in self.mapping or b in self.mapping:
                raise ValueError(f"Invalid plugboard pair: {a}{b}")
            self.mapping[a] = b
            self.mapping[b] = a

    def swap(self, letter):
        return self.mapping.get(letter, letter)


class Enigma:
    def __init__(self, positions="AAA", plugboard_pairs=()):
        """positions: start letters of the left, middle and right rotors."""
        positions = positions.upper()
        if len(positions) != 3 or any(p not in ALPHABET for p in positions):
            raise ValueError("Positions must be three letters, e.g. 'AAA'.")

        self.left = Rotor(*ROTOR_I, positions[0])
        self.middle = Rotor(*ROTOR_II, positions[1])
        self.right = Rotor(*ROTOR_III, positions[2])  # fast rotor
        self.plugboard = Plugboard(plugboard_pairs)

    def step(self):
        """Rotor stepping with double stepping of the middle rotor."""
        if self.middle.at_notch():
            self.left.rotate()
            self.middle.rotate()
        elif self.right.at_notch():
            self.middle.rotate()
        self.right.rotate()

    def encrypt_letter(self, letter):
        self.step()

        letter = self.plugboard.swap(letter)

        # Forward path: right -> middle -> left
        letter = self.right.forward(letter)
        letter = self.middle.forward(letter)
        letter = self.left.forward(letter)

        letter = REFLECTOR[ALPHABET.index(letter)]

        # Backward path: left -> middle -> right
        letter = self.left.backward(letter)
        letter = self.middle.backward(letter)
        letter = self.right.backward(letter)

        return self.plugboard.swap(letter)

    def encrypt(self, message):
        result = ""
        for letter in message.upper():
            result += self.encrypt_letter(letter) if letter in ALPHABET else letter
        return result


if __name__ == "__main__":
    message = input("Enter the text to encrypt: ")
    start = input("Enter start positions (e.g. AAA): ") or "AAA"
    pairs = [("A", "B"), ("C", "D")]  # example plugboard settings

    encrypted = Enigma(start, pairs).encrypt(message)
    print("Encrypted text:", encrypted)

    # Decryption: same machine, same initial settings
    decrypted = Enigma(start, pairs).encrypt(encrypted)
    print("Decrypted text:", decrypted)
