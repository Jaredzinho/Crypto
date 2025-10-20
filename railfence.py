## CIS3362
## Written by Jared Camilo
## Railfence cipher execution


## We will create a function to create the amount of arrays based on n
def initRows(n):
    rows = []

    for i in range(n):
        rows.append("")

    return rows

## Now we will encrypt by filling each array and moving up and down to determine placement
def encrypt(rows, plainText):
    n  = len(rows)
    currentRow = 0
    direction = 1 
    
    ## We will fill the current row with the current character and then move down the array by using direction as a flag 
    for char in plainText:
        rows[currentRow] += char
        currentRow += direction
        
        ## We will use if statements to ensure the placement doesn't 
        # go out of bounds to avoid unexpected behavior
        ## If currentRow == n that means it is at the bottom and must move up 
        if currentRow == n:
            currentRow = n - 2
            direction = -1
        ## If currentRow == -1 that means it is at the top and must move down
        elif currentRow == -1:
            currentRow = 1
            direction = 1
            
    return rows

## We will complete the encryption by printing the message based on what r is 
def printMessage(rows, r):
    n = len(rows)
    rowNumbers = []
    ## We will assign row numbers to rows by subtracting 1 for 0 based 
    # then adding i for the true position and doing modulo n incase the number grows out of bounds
    for i in range(n):
        rowNumber = ((r-1)+i) % n
        rowNumbers.append(rowNumber)

    ## Now we loop through creating the cipher text by 
    # appending the rows to eachother based on row number
    cipher = ""
    for i in (rowNumbers):
        cipher += rows[i]
        
    ##print(cipher) 
    ## I switched this function to return the message rather than print so it can print all the encryptions at the end
    return cipher


## Main function to take parameters and do function calls
def main():
    ## We create an array to maintain throughout the program that will append all encrypted messages
    results = []
    messages = int(input())
    
    ## I used split to take multiple output on one line and 
    # strip to ensure that it only takes in the message and no whitespace or linebreaks
    for i in range(messages):
        n, r = map(int, input().split())
        message = input().strip()
        
        rows = initRows(n)
        rows = encrypt(rows, message)
        cipherText = printMessage(rows, r)
        results.append(cipherText)

    ## Now we print the results 
    for cipher in (results):
        print(cipher)


main()