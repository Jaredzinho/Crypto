# CIS3362
# Written by Jared Camilo

# This script includes functions for trigram position finding and Vigenère cipher decryption.

## Portion of code I wrote to find the length by numbering positions
def findPosition(cipherText, trigram): 
    positions = []
    for i in range(len(cipherText) - len(trigram) + 1):
        if cipherText.startswith(trigram, i): 
            positions.append(i)
    return positions


message = input("Enter ciphertext\n")
trigram = input("Enter trigram to find\n")
position = findPosition(message, trigram)
print("Positions:", position)

## Edited vigenere code
plaintext = input("Enter your message (letters only)\n").lower()
key = input("Enter your key (letters only)\n").lower()

plaintextints = [ord(ch) - ord('a') for ch in plaintext]
keyints = [ord(ch) - ord('a') for ch in key]

print("Cipher = ", end='')
for i in range (len(plaintext)):
    print(chr((plaintextints[i] - keyints[i % len(key)]) % 26 + ord('a')), end='')