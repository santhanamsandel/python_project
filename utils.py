import re
from functools import reduce
from typing import Dict, Any, List

# ----------------------------------------------------
# 1. STRINGS, SLICING & REGEX BASICS
# ----------------------------------------------------

def validate_email(email: str) -> bool:
    """
    Validates an email address using regular expressions (re module).
    Demonstrates: Built-in 're' module, Regex syntax.
    """
    # Pattern for basic email validation
    pattern = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    return bool(re.match(pattern, email.strip()))


def parse_promo_code(code: str) -> float:
    """
    Parses a promo code to extract the discount percentage.
    Example: "SAVE25" -> 0.25 (25% discount).
    Demonstrates: String methods (upper, startswith, isdigit), Slicing, and Type Casting.
    """
    code = code.strip().upper()
    
    # Check if the code starts with a valid prefix
    if code.startswith("SAVE"):
        # Slice from index 4 to the end to get the numeric part (e.g. "SAVE20" -> "20")
        discount_slice = code[4:]
        
        # Validate that the sliced part is indeed a digit
        if discount_slice.isdigit():
            # Type Cast: Convert string to integer, then calculate fractional percentage
            discount_percent = int(discount_slice)
            if 0 < discount_percent <= 100:
                return discount_percent / 100.0
                
    return 0.0


# ----------------------------------------------------
# 2. RECURSION (BASIC)
# ----------------------------------------------------

def print_category_tree(tree: Dict[str, Any], indent_level: int = 0) -> None:
    """
    Recursively prints a nested category dictionary hierarchy.
    Demonstrates: Recursion base case, Recursive steps, String replication ("  " * indent).
    
    Example Structure:
    {
      "Electronics": {
         "Computers": {
            "Laptops": {},
            "Accessories": {}
         }
      }
    }
    """
    # Loop over the dictionary keys at the current level
    for category, subcategories in tree.items():
        # Print category name indented based on the recursion depth
        print("    " * indent_level + f"└─ {category}")
        
        # Recursive Step: If the subcategory dictionary is not empty, recurse down
        if subcategories:
            print_category_tree(subcategories, indent_level + 1)


def build_category_tree(category_paths: List[str]) -> Dict[str, Any]:
    """
    Helper to turn a list of flat path strings into a nested dictionary structure.
    Example: ["Electronics/Computers/Laptops"] -> {"Electronics": {"Computers": {"Laptops": {}}}}
    """
    tree: Dict[str, Any] = {}
    for path in category_paths:
        parts = path.split("/")
        current = tree
        for part in parts:
            if part not in current:
                current[part] = {}
            current = current[part]
    return tree


# ----------------------------------------------------
# 3. LAMBDA, MAP, FILTER, REDUCE
# ----------------------------------------------------

def calculate_cart_summary(cart_details: List[Dict[str, Any]], tax_rate: float, discount: float) -> Dict[str, float]:
    """
    Calculates final figures from cart details.
    Demonstrates: Lambda functions, Map, Filter, Reduce, List comprehensions.
    
    cart_details structure:
    List of {"price": float, "quantity": int, "name": str}
    """
    # Lambda function to calculate basic subtotal per item
    item_subtotal_func = lambda item: item["price"] * item["quantity"]
    
    # 1. MAP: Calculate subtotals for each item in the cart
    subtotals = list(map(item_subtotal_func, cart_details))
    
    # 2. REDUCE: Sum all items subtotals (using functools.reduce)
    total_subtotal = reduce(lambda acc, price: acc + price, subtotals, 0.0)
    
    # Apply discount (using simple operator arithmetic)
    discount_amount = total_subtotal * discount
    discounted_subtotal = total_subtotal - discount_amount
    
    # Apply tax
    tax_amount = discounted_subtotal * tax_rate
    final_total = discounted_subtotal + tax_amount
    
    # 3. FILTER: Demonstrate filtering items over $100 for premium shipping/analytics check
    expensive_items = list(filter(lambda item: item["price"] > 100.0, cart_details))
    expensive_count = len(expensive_items)
    
    # 4. COMPREHENSION: Create list of names of expensive products
    expensive_names = [item["name"] for item in expensive_items]
    
    return {
        "subtotal": round(total_subtotal, 2),
        "discount_amount": round(discount_amount, 2),
        "tax_amount": round(tax_amount, 2),
        "final_total": round(final_total, 2),
        "expensive_count": float(expensive_count),
        "expensive_names": expensive_names
    }
