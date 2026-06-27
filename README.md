# X-Mart Self Billing Counter

A desktop self-billing and billing-management application built with Python Tkinter. The app lets a cashier enter customer details, choose products from a category-driven menu, add items to a cart, generate a bill, save it as a text file, search previous bills, and print the current bill.

## Features

- Customer detail entry: name, phone number, and email
- Category, sub-category, and product selection
- Auto-filled prices for supported products
- Add multiple items to a bill
- Generate subtotal, tax, and total amount
- Save bills as text files in the `bills/` folder
- Search bills by bill number
- Print the bill from the application
- Clear the current form and start a new bill

## Requirements

- Python 3
- `tkinter`
- `Pillow`
- Windows for the built-in print action, because the app uses `os.startfile()`

## How to Run

1. Make sure the project folder contains the required `images/` assets used by the interface.
2. Open a terminal in the project directory.
3. Install dependencies if needed:

   ```bash
   pip install pillow
   ```

4. Run the main application:

   ```bash
   python mai.py
   ```

## Usage

1. Enter the customer details.
2. Select a category, sub-category, product, and quantity.
3. Click **Add to Cart** for each item.
4. Click **Generate Bill** to calculate the totals.
5. Use **Save Bill** to store the bill as a text file in `bills/`.
6. Use **Search** to load an existing bill by bill number.
7. Use **Print Bill** to send the bill to the printer.

## Project Structure

- `mai.py` - main Tkinter application
- `bills/` - saved bill text files
- `images/` - UI image assets expected by the app

## Notes

- Bill numbers are generated automatically.
- Saved bill files use the format `bills/<bill number>.txt`.
- The app currently supports clothing, lifestyle, and mobile product groups.
- If the `images/` folder is missing, the app will not start correctly.
