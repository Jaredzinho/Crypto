# CIS3362
# Written by Jared Camilo

# Main function
def main():
    encryptedText = input("Enter your message:\n")

    choice = input("What would you like to do?\n" \
            " 1. Shift\n " \
            "2. Affine Encrypt\n " \
            "3. Affine Decrypt\n")    

    if (choice == "1"):
        bruteForceShift(encryptedText)
    elif (choice == "2"): 
        a = int(input("Enter your a key: "))
        b = int(input("Enter your b key: "))
        affineEncrypt(encryptedText, a ,b)
    elif (choice == "3"):
        affineDecrypt(encryptedText)
    else:
        print("Select a proper choice!\n")


# Loop through every choice and print the key # to make filtering easier
def bruteForceShift(encrypted):
    print("Encrypted text: ", encrypted)
    for i in range(26):
        print("Key #",26 - i,  " ", end ="")
        for j in range(len(encrypted)):
            print(chr((ord(encrypted[j]) - ord('a') + i) %26 + ord('a')), end="")
        print()

# The affine function used for encryption and decryption
def affine(plain,a,b):
    # Store result here.
    res = ""

    # Go through each letter.
    for x in plain:

        # Numeric value of ciphertext letter 0 - 25
        cipherNum = (a*(ord(x)-ord('a'))+b)%26

        # Map to character and add to result.
        res = res + chr(cipherNum+ord('a'))
    return res

# Encrypt function
def affineEncrypt(plainText, a, b):
    cipher = affine(plainText, a, b)
    print("Encrypted msg:", cipher)
    return cipher

# Decrypt function, used all valid a keys to brute force decrypt the message
def affineDecrypt(cipherText):
    possibleAVals = [1, 3, 5, 7, 9, 11, 15, 17, 21, 23, 25]

    for a in possibleAVals:
        inverseA = findInverse(a)
        for b in range(26):
            decryptedB = (-inverseA * b) % 26
            plainText = affine(cipherText, inverseA, decryptedB)
            print("Decrypted msg:\n", plainText)

# Helper function to find a
def findInverse(a):
    for x in range(1, 26):
        if (a * x) % 26 == 1:
            return x
    return None
        
# Helper function to find b

main()