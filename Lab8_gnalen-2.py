"""
program name: Lab8_gnalen-2.py
Author: Gnalen Mara
Purpose: This program is designed to check if a 12 digit UPC code is real or not. It takes
         the first 11 digits, calculates what the last digit should be, and then compares it
         to the one the user inputted. It tells the user if the UPC is valid or not.
Starter code: No external starter code was used
Date: 03/06/2026

"""

while True:
    upc = input("Enter a 12 digit UPC code: ")

    def find_UPC(first_eleven):
        """this code calculates and returns the UPC and check digit for the first 11 digits"""
        odd_sum = sum(int(first_eleven[i]) for i in range(0, 11, 2))
        odd_sum *= 3
        even_sum = sum(int(first_eleven[i]) for i in range(1, 11, 2))
        total = odd_sum + even_sum
        check_digit = (10 - (total % 10)) % 10
        return check_digit
    if len(upc) != 12 or not upc.isdigit():
        print("Error: UPC must be 12 digits and contain only numbers.\n")
        continue
    first_eleven = upc[:11]
    provided_digit = upc[11]
    print(f"\nThe first 11 digits are:  '{first_eleven}'")
    print(f"The provided check digit is: '{provided_digit}'\n")
    print("calculating...")
    expected_digit = find_UPC(first_eleven)
    print(f"The expected check digit is:{expected_digit}.\n")
    if expected_digit == int(provided_digit):
        print ("This is a valid UPC code.\n")
    else:
        print("This is an invalid UPC code.\n")
        break
