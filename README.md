# BestBuy-POS-Project-2026
 Authors: [Kymani Reid-Hewitt]
Date Created: April 3, 2026
Course: ITT103
GitHub Public URL to Code: [https://github.com/kreid-hewitt/BestBuy-POS-Project-2026]

--- PURPOSE OF THE PROGRAM ---
The Best Buy Retail POS System is designed to automate the checkout process for a 
small retail store. It manages a product inventory, allows cashiers to build 
a customer's shopping cart, handles stock validation, calculates taxes and 
discounts, and generates a professional receipt.

--- HOW TO RUN THE PROGRAM ---
1. Ensure Python 3.x is installed on your machine.
2. Download the file: Lastname.Firstname-POS-ITT103-SP2026.py
3. Open a terminal or command prompt.
4. Navigate to the folder containing the file.
5. Run the command: python Lastname.Firstname-POS-ITT103-SP2026.py
6. Follow the on-screen menu instructions.

--- MODIFICATIONS & FEATURES ---
[Inventory Management]: Uses a dictionary to store price and stock. 
Automatically deducts stock when items are added to the cart and returns stock 
if items are removed.

[Discount Logic]: Implemented a 5% discount for transactions exceeding $5000 
to encourage bulk purchases.

[Validation]: The system includes 'try-except' blocks to prevent the program 
from crashing if a user enters text instead of a number for prices or quantities.

[Stock Alerts]: A low-stock alert triggers at the start of every menu loop if 
any item falls below 5 units.

--- ASSUMPTIONS & LIMITATIONS ---
- Assumption: All prices are in the local currency ($).
- Assumption: The tax rate is fixed at 10%.
- Limitation: The inventory is reset to its default values every time the 
  program is restarted (no persistent database/file storage).
- Limitation: Product names must be typed correctly (though the system 
  is case-insensitive).
