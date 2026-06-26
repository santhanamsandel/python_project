# 2-Hour Python Crash Course: E-Commerce Console Store

Welcome! This repository houses a single, unified codebase designed to teach the core concepts of Python programming within a tight **2-hour lecture/workshop window**. 

Instead of teaching abstract concepts in isolation, students will build and run a fully functional, multi-module **E-Commerce CLI Store & Order Analytics Dashboard**.

---

## 📋 Course Syllabus Map (2 Hours Total)

Below is the recommended timeline and curriculum breakdown mapping Python core topics directly to the files and functions in this project.

| Time | Duration | Topic | Code File & Section | Key Concepts Covered |
| :--- | :--- | :--- | :--- | :--- |
| **00:00 - 00:15** | 15 mins | **Installation & Basics** | Terminal setup, [`main.py`](file:///Users/santhanaml/Desktop/Demo/python/main.py#L1-L15) | Virtual envs, imports, variables, indentation, comments |
| **00:15 - 00:35** | 20 mins | **Control Flow & Inputs** | [`main.py`](file:///Users/santhanaml/Desktop/Demo/python/main.py#L42-L73) | loops (`while`), checks (`if-elif-else`), `break`/`continue`, user input, type casting |
| **00:35 - 00:55** | 20 mins | **Data Structures & Strings**| [`utils.py`](file:///Users/santhanaml/Desktop/Demo/python/utils.py#L6-L35), [`models.py`](file:///Users/santhanaml/Desktop/Demo/python/models.py#L90-L95) | Lists, dicts, email validation (Regex), coupon extraction (Slicing & String methods) |
| **00:55 - 01:15** | 20 mins | **Functional & Recursion** | [`utils.py`](file:///Users/santhanaml/Desktop/Demo/python/utils.py#L38-L100) | Recursion (Category tree printing), Map, Filter, Reduce, Lambda functions, List comprehensions |
| **01:15 - 01:40** | 25 mins | **Object-Oriented Programming** | [`models.py`](file:///Users/santhanaml/Desktop/Demo/python/models.py#L3-L87) | Classes, dunder methods, Encapsulation, Abstraction, Inheritance, Polymorphism |
| **01:40 - 01:55** | 15 mins | **Files & Exception Handling** | [`data_storage.py`](file:///Users/santhanaml/Desktop/Demo/python/data_storage.py#L9-L96) | Reading/writing JSON/CSV/TXT files, resource safety (`with`), Try-Except-Finally, Custom Exceptions |
| **01:55 - 02:00** | 05 mins | **Live Demo & Wrap-Up** | System Execution | Running `python3 main.py` and verifying receipts/CSV logs |

---

## 🛠️ Step-by-Step Teaching Script

### Module 1: Environment & Setup (15 Mins)
* **Objective**: Introduce virtual environments, comments, variables, and code modularity.
* **Talking Points**:
  - Why virtual environments? To keep project dependencies isolated.
  - Show the setup commands at the top of [`main.py`](file:///Users/santhanaml/Desktop/Demo/python/main.py):
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
  - Point out import statements. Explain how custom modules (`models`, `utils`, `data_storage`) are loaded relative to the working directory.

### Module 2: User Inputs, Conditionals & Loops (20 Mins)
* **Objective**: Show how programs capture inputs, check conditions, and loop infinitely.
* **Code Highlight**: [`main.py` lines 42-73](file:///Users/santhanaml/Desktop/Demo/python/main.py#L42-L73)
  - **Inputs & Sanitization**: Explain `input("...").strip().lower()`. Show how `.strip()` cleans whitespace.
  - **Loops & break/continue**:
    - Show `while True:` as an infinite loop.
    - Show how `continue` resets the loop (if the username is empty or email validation fails).
    - Show how `break` stops the loop.
  - **Type Casting**: Point out `int(prod_id_in)` in Option 3 of `main.py`. Explain that all console inputs are strings and must be cast to numerical types using `int()` or `float()` to perform arithmetic operations.

### Module 3: String Slicing, Regex & Standard Collections (20 Mins)
* **Objective**: Explain collections (Lists, Dicts, Sets), basic Regex patterns, and string slicing.
* **Code Highlight 1**: [`utils.py` lines 6-35](file:///Users/santhanaml/Desktop/Demo/python/utils.py#L6-L35)
  - **Regex**: Look at `validate_email()`. Point out the pattern. The character class `[a-zA-Z0-9_.+-]` validates allowed characters, `@` checks domain boundaries, and `\.` checks for the period.
  - **Slicing**: Look at `parse_promo_code()`. Explain the slice `code[4:]`. If the code is `SAVE20`, `code[4:]` grabs characters from index 4 to the end, resulting in `"20"`.
* **Code Highlight 2**: [`models.py` User Class](file:///Users/santhanaml/Desktop/Demo/python/models.py#L90-L105)
  - **Dictionaries**: Explain `self.cart = {}` as a dictionary map of `{product_id: quantity}`.
  - Explain standard lookup using `self.cart.get(product_id, 0)`.

### Module 4: Functions, Recursion & Functional Programming (20 Mins)
* **Objective**: Teach functions, basic recursion, map/filter/reduce, and list comprehensions.
* **Code Highlight 1 (Recursion)**: [`utils.py` lines 38-70](file:///Users/santhanaml/Desktop/Demo/python/utils.py#L38-L70)
  - Explain recursion as a function calling itself with a simpler subproblem.
  - Highlight the base case: If there are no subcategories, the function terminates.
  - Trace `print_category_tree(tree)` printing nested nodes like a directory layout using `"    " * indent_level`.
* **Code Highlight 2 (Functional)**: [`utils.py` lines 73-118](file:///Users/santhanaml/Desktop/Demo/python/utils.py#L73-L118)
  - **Lambda**: Show `item_subtotal_func = lambda item: item["price"] * item["quantity"]` as a short, anonymous function.
  - **Map**: Explain how `map()` applies the lambda to all items in the cart.
  - **Reduce**: Highlight `reduce(lambda acc, price: acc + price, subtotals, 0.0)` summing the prices cumulatively.
  - **Filter**: Point out `filter(lambda item: item["price"] > 100.0, cart_details)` filtering for expensive goods.
  - **List Comprehensions**: Explain `[item["name"] for item in expensive_items]` as a pythonic shortcut for creating new list containers.

### Module 5: Object-Oriented Programming (25 Mins)
* **Objective**: Demystify Abstraction, Inheritance, Encapsulation, and Polymorphism.
* **Code Highlight**: [`models.py`](file:///Users/santhanaml/Desktop/Demo/python/models.py)
  - **Abstraction**:
    - Highlight `class Product(ABC)`.
    - Point out `@abstractmethod` on `calculate_total_price()` and `get_details()`. Explain that you cannot instantiate a raw `Product` directly; it is an abstract blueprint.
  - **Inheritance**:
    - Point out `class PhysicalProduct(Product)` and `class DigitalProduct(Product)`. They inherit all attributes and base logic from `Product`.
    - Explain `super().__init__(...)` passing initialization upward.
  - **Encapsulation**:
    - Look at `self.__price`. The double underscore makes price a private variable.
    - Show the getter `@property` and setter `@price.setter`. Discuss why we do this: to validate and prevent invalid states (e.g. preventing negative prices: `if new_price < 0: raise ValueError(...)`).
  - **Polymorphism**:
    - Discuss how `PhysicalProduct` and `DigitalProduct` have different calculations for `calculate_total_price()`. The Physical version includes shipping cost based on weight, while the Digital version has flat pricing.
    - In `main.py`, we call `p.get_details()` for each product. The interpreter dynamically executes the correct subclass implementation depending on the object's type!

### Module 6: Reading/Writing Files & Exceptions (15 Mins)
* **Objective**: Showcase robust file handling (JSON, CSV, TXT) and `try/except` practices.
* **Code Highlight**: [`data_storage.py`](file:///Users/santhanaml/Desktop/Demo/python/data_storage.py)
  - **Resource Management**: Explain the `with open(...)` construct. It automatically closes files when finished, preventing resource leaks.
  - **JSON**: Highlight `json.load(file)` converting raw catalog text to structured Python dictionaries.
  - **CSV**: Show `csv.writer(file)` logging details to a spreadsheet format.
  - **Exception Handling**:
    - Discuss standard exceptions like `FileNotFoundError` and `json.JSONDecodeError`.
    - Explain how `try/except` prevents program crashes and allows graceful fallbacks (like instantiating default catalog models if files are missing).
    - Point out the custom class `DataStorageError(Exception)`. Explain how inheriting from `Exception` creates specialized error types.

---

## 🏃 Running the Live Demo

To run the interactive project, navigate to the folder and run:
```bash
python3 main.py
```

### Scripted Walkthrough for the Teacher:
1. **Run the script** and enter a valid username and a valid email (e.g. `teacher@test.com`).
2. Select **Option 2** (Recursive categories) to show how hierarchical taxonomy strings are parsed and displayed recursively.
3. Select **Option 1** to print catalog products, emphasizing the difference in output formats (Polymorphism).
4. Select **Option 3** twice to add products to the cart:
   - Enter Product ID: `101`, Quantity: `2` (Physical laptop).
   - Enter Product ID: `201`, Quantity: `1` (Digital video course).
5. Select **Option 4** to check out:
   - Input coupon code: `SAVE10`.
   - Complete checkout by confirming with `yes`.
6. **Open the files** in your editor:
   - View `orders.csv` to see the transaction appended.
   - View `receipt_*.txt` to see the customized invoice generated.
