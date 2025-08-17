# Function to calculate discount
def calculate_discount(price, discount_percent):
    """
    This function calculates the final price after applying a discount.
    If the discount is 20% or higher, apply it.
    Otherwise, return the original price.
    """
    if discount_percent >= 20:
        discount_amount = (discount_percent / 100) * price
        return price - discount_amount
    else:
        return price


# Main program
try:
    # Prompt user for input
    price = float(input("Enter the original price: "))
    discount_percent = float(input("Enter the discount percentage: "))

    # Calculate final price
    final_price = calculate_discount(price, discount_percent)

    # Print result
    print(f"The final price is: {final_price}")
except ValueError:
    print("Invalid input! Please enter numeric values.")
