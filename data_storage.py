import json
import csv
import os
from datetime import datetime
from typing import List, Dict, Any
from models import Product, PhysicalProduct, DigitalProduct

class DataStorageError(Exception):
    """Custom Exception to demonstrate exception inheritance and custom error reporting."""
    pass


def load_catalog(filepath: str) -> List[Product]:
    """
    Loads product data from a JSON file and instantiates concrete subclass objects.
    Demonstrates: Reading JSON, Try/Except block, Specific error catching, Polymorphic instantiation.
    """
    products = []
    
    # Check if file exists to prevent blind try-except
    if not os.path.exists(filepath):
        # We can still wrap it in a try-block to demonstrate FileNotFoundError for students
        pass

    try:
        # 'with' statement guarantees correct file closing even if exceptions occur
        with open(filepath, "r", encoding="utf-8") as file:
            data = json.load(file)
            
            # Map dictionary items to Python objects
            for item in data:
                # Type check and safe dictionary retrieval
                p_type = item.get("type", "").lower()
                p_id = int(item["id"])
                p_name = str(item["name"])
                p_price = float(item["price"])
                p_category = str(item["category"])

                if p_type == "physical":
                    # Instantiate PhysicalProduct subclass
                    product = PhysicalProduct(
                        product_id=p_id,
                        name=p_name,
                        price=p_price,
                        category=p_category,
                        weight=float(item["weight"]),
                        shipping_cost_per_kg=float(item["shipping_cost_per_kg"])
                    )
                elif p_type == "digital":
                    # Instantiate DigitalProduct subclass
                    product = DigitalProduct(
                        product_id=p_id,
                        name=p_name,
                        price=p_price,
                        category=p_category,
                        file_size_mb=float(item["file_size_mb"]),
                        download_url=str(item["download_url"])
                    )
                else:
                    print(f"Warning: Unknown product type '{p_type}' skipped.")
                    continue
                
                products.append(product)
                
    except FileNotFoundError:
        # Catch specific missing file exception
        raise DataStorageError(f"Critical Error: Catalog file not found at '{filepath}'. Please check path.")
    except json.JSONDecodeError as jde:
        # Catch JSON corruption / parsing issues
        raise DataStorageError(f"Critical Error: Failed parsing catalog JSON. Details: {jde}")
    except KeyError as ke:
        # Catch missing keys in data dictionary
        raise DataStorageError(f"Critical Error: Missing required product attribute in JSON: {ke}")
    except Exception as e:
        # Catch-all block for other unforeseen OS/IO exceptions
        raise DataStorageError(f"An unexpected storage error occurred: {e}")
        
    return products


def log_order_csv(filepath: str, username: str, summary: Dict[str, Any]) -> None:
    """
    Logs order metadata to a CSV audit log. Appends if file exists, creates otherwise.
    Demonstrates: Writing/Appending CSV, CSV writer module, formatting datetimes.
    """
    file_exists = os.path.exists(filepath)
    
    try:
        with open(filepath, mode="a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            
            # Write header if file is newly created
            if not file_exists:
                writer.writerow(["Timestamp", "Username", "Subtotal", "DiscountAmount", "TaxAmount", "FinalTotal"])
            
            # Write details row
            writer.writerow([
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                username,
                summary["subtotal"],
                summary["discount_amount"],
                summary["tax_amount"],
                summary["final_total"]
            ])
    except PermissionError:
        raise DataStorageError(f"Permission Denied: Cannot write to orders log at '{filepath}'. Is it open in Excel?")
    except Exception as e:
        raise DataStorageError(f"Failed to record order in CSV log: {e}")


def save_receipt_txt(filepath: str, receipt_content: str) -> None:
    """
    Writes a formatted invoice to a plain text receipt file.
    Demonstrates: Writing to a TXT file, overwriting modes, resource safety.
    """
    try:
        with open(filepath, mode="w", encoding="utf-8") as file:
            file.write(receipt_content)
    except Exception as e:
        raise DataStorageError(f"Failed to save customer invoice: {e}")
