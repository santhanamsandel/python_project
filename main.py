r"""
================================================================================
TechZone CLI Store - Interactive Python Teaching Console
================================================================================
TEACHING GUIDE & SETUP INSTRUCTIONS:
1. Virtual Environment Setup (Explain to students how to isolate dependencies):
   $ python3 -m venv venv
   $ source venv/bin/activate    # On Windows: venv\Scripts\activate
2. Run the application:
   $ python3 main.py
================================================================================
"""

import sys
import os
from typing import List

# Import our custom modules (Demonstrating modular software architecture)
from models import Product, User
from utils import (
    validate_email,
    parse_promo_code,
    print_category_tree,
    build_category_tree,
    calculate_cart_summary
)
from data_storage import (
    load_catalog,
    log_order_csv,
    save_receipt_txt,
    DataStorageError
)

# Constant defining tax rate and file names (Demonstrates global variable conventions)
TAX_RATE = 0.08  # 8% State Tax
CATALOG_FILE = "catalog.json"
ORDERS_LOG_FILE = "orders.csv"

def display_menu():
    print("\n" + "=" * 50)
    print("             TechZone Store Menu")
    print("=" * 50)
    print("1. View Catalog (Product List & Class Details)")
    print("2. View Categories (Recursive Taxonomy Tree)")
    print("3. Add Product to Shopping Cart")
    print("4. View Cart & Checkout")
    print("5. Exit Store")
    print("=" * 50)


def main():
    print("Welcome to the E-Commerce CLI System!")
    
    # ----------------------------------------------------
    # 1. SETUP CATALOG & LOADING (File exceptions)
    # ----------------------------------------------------
    try:
        products: List[Product] = load_catalog(CATALOG_FILE)
    except DataStorageError as dse:
        print(f"Startup Failure: {dse}")
        print("Creating a dummy catalog to proceed with the demo...")
        # Fallback catalog data if file fails to load
        from models import PhysicalProduct, DigitalProduct
        products = [
            PhysicalProduct(101, "Demo Notebook", 1000.0, "Electronics/Laptops", 1.5, 10.0),
            DigitalProduct(201, "Demo Guide PDF", 15.0, "Education/Ebooks", 2.5, "https://example.com/demo.pdf")
        ]
    
    # Map products by ID for fast dictionary lookups
    product_map = {p.id: p for p in products}

    # ----------------------------------------------------
    # 2. USER REGISTRATION (Input, Conditionals, Loops, Regex)
    # ----------------------------------------------------
    print("\n--- Customer Registration ---")
    
    # Loop representing validation check
    while True:
        username = input("Enter your username: ").strip()
        if not username:
            print("Username cannot be blank. Try again.")
            continue  # Continue statement returns flow back to input
        break
        
    while True:
        email = input("Enter your email address: ").strip()
        # Verify email using custom regex verification from utils.py
        if validate_email(email):
            print(f"Email verified successfully: {email}")
            break
        else:
            print("Invalid email format! Example format: student@code.com. Try again.")
            continue

    # Conditional check for customer status
    tier_input = input("Are you a Premium store loyalty member? (yes/no): ").strip().lower()
    user_tier = "Premium" if tier_input in ["yes", "y", "true"] else "Standard"
    
    # Initialize User account (OOP instantiation)
    current_user = User(username=username, email=email, user_type=user_tier)
    print(f"\nAccount created for {current_user.username} ({current_user.user_type} Member)!")

    # ----------------------------------------------------
    # 3. INTERACTIVE CONSOLE MENU LOOP
    # ----------------------------------------------------
    while True:
        display_menu()
        choice = input("Enter selection (1-5): ").strip()
        
        # Choice 1: Print products and demonstrate inheritance & polymorphism
        if choice == "1":
            print("\n--- Available Products (Polymorphic Details) ---")
            for p in products:
                # 1. Prints the generic dunder __str__ presentation
                print(f"\nProduct: {p}")
                # 2. Prints unique attributes derived via Polymorphic get_details method
                print(f"  └─ Details: {p.get_details()}")
        
        # Choice 2: Print hierarchical categories recursively
        elif choice == "2":
            print("\n--- Product Catalog Category Tree (Recursion) ---")
            # Build list of category strings from active products
            paths = [p.category for p in products]
            category_tree = build_category_tree(paths)
            # Print the tree structures recursively
            print_category_tree(category_tree)
            
        # Choice 3: Add products to customer cart dictionary
        elif choice == "3":
            print("\n--- Add to Shopping Cart ---")
            try:
                # Type Casting: convert input to integer ID
                prod_id_in = input("Enter Product ID: ").strip()
                if not prod_id_in.isdigit():
                    print("Error: Product ID must be numeric.")
                    continue
                prod_id = int(prod_id_in)

                # Conditional check to ensure product exists
                if prod_id not in product_map:
                    print(f"Product with ID {prod_id} not found in catalog!")
                    continue
                
                selected_product = product_map[prod_id]
                
                # Type Casting: convert input to integer quantity
                qty_in = input(f"Enter quantity of '{selected_product.name}': ").strip()
                if not qty_in.isdigit():
                    print("Error: Quantity must be a positive integer.")
                    continue
                qty = int(qty_in)
                
                if qty <= 0:
                    print("Quantity must be greater than zero.")
                    continue
                
                # Encapsulate state mutations on User model
                current_user.add_to_cart(prod_id, qty)
                print(f"Added {qty}x '{selected_product.name}' to cart.")
                
            except ValueError:
                print("Error: Input value could not be successfully cast to an integer.")
                
        # Choice 4: Checkout cart & run analytics via functional Python
        elif choice == "4":
            print("\n--- Shopping Cart / Checkout ---")
            
            if not current_user.cart:
                print("Your shopping cart is empty! Add items first.")
                continue
                
            # Compile list of dicts to pass to functional analytics
            cart_details = []
            for p_id, qty in current_user.cart.items():
                p = product_map[p_id]
                # Calculate subtotal using polymorphic method logic (incorporating weight for physical items)
                total_product_cost = p.calculate_total_price(qty)
                cart_details.append({
                    "name": p.name,
                    # We pass the calculated per-item total cost directly
                    "price": total_product_cost / qty, 
                    "quantity": qty
                })
                
            # Check for promotion code discounts
            promo = input("Enter discount promo code (e.g. SAVE10, SAVE25) or Enter to skip: ").strip()
            discount_percent = parse_promo_code(promo) if promo else 0.0
            
            if discount_percent > 0.0:
                print(f"Promo Code Applied: {discount_percent * 100:.0f}% Off Subtotal!")
            elif promo:
                print("Invalid or expired promo code.")

            # Apply premium discount modifier (Loyalty Perk)
            if current_user.user_type == "Premium":
                print("Premium Member Discount: Extra 5% off subtotal!")
                discount_percent += 0.05
                
            # Perform Map/Filter/Reduce Calculations
            summary = calculate_cart_summary(cart_details, TAX_RATE, discount_percent)
            
            # Print invoice
            print("\n" + "-" * 40)
            print("                 INVOICE")
            print("-" * 40)
            for item in cart_details:
                print(f"{item['name']:<25} x{item['quantity']:<3} ${item['price'] * item['quantity']:>8.2f}")
            print("-" * 40)
            print(f"Subtotal:                             ${summary['subtotal']:>8.2f}")
            print(f"Discount Applied:                    -${summary['discount_amount']:>8.2f}")
            print(f"Sales Tax (8%):                       ${summary['tax_amount']:>8.2f}")
            print(f"FINAL TOTAL DUE:                      ${summary['final_total']:>8.2f}")
            print("-" * 40)
            
            # Analytics details using list comprehensions & filter outputs
            if summary["expensive_names"]:
                print(f"Premium items purchased (> $100.00): {', '.join(summary['expensive_names'])}")
            
            confirm = input("\nConfirm payment & complete checkout? (yes/no): ").strip().lower()
            if confirm in ["yes", "y"]:
                try:
                    # Write CSV transaction log
                    log_order_csv(ORDERS_LOG_FILE, current_user.username, summary)
                    
                    # Generate invoice receipt text file
                    receipt_text = f"TechZone Invoice\nDate: {ORDERS_LOG_FILE}\nCustomer: {current_user.username}\nTotal Paid: ${summary['final_total']}\nThank you for shopping with us!"
                    receipt_filename = f"receipt_{current_user.username}_{int(summary['final_total'])}.txt"
                    save_receipt_txt(receipt_filename, receipt_text)
                    
                    print(f"\nPayment approved! Transaction recorded in '{ORDERS_LOG_FILE}'.")
                    print(f"Formatted receipt invoice printed to file: '{receipt_filename}'")
                    current_user.clear_cart()
                except DataStorageError as dse:
                    print(f"\nOrder Logging Error: {dse}")
            else:
                print("Checkout cancelled. Items kept in cart.")
                
        # Choice 5: Break the infinite loop and close application
        elif choice == "5":
            print("\nThank you for visiting TechZone CLI Store. Goodbye!")
            break
            
        else:
            print("Invalid selection! Please input a number between 1 and 5.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Exiting CLI store. Goodbye!")
        sys.exit(0)
