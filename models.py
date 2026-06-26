from abc import ABC, abstractmethod

class Product(ABC):
    """
    Abstract Base Class demonstrating ABSTRACTION.
    Defines the structural blueprint and contract for all products.
    """
    # Class variable (shared across all instances)
    store_name = "Python E-Commerce CLI"

    def __init__(self, product_id: int, name: str, price: float, category: str):
        self.id = product_id
        self.name = name
        self.category = category
        # ENCAPSULATION: Using a private attribute (__price) to prevent direct unauthorized mutation.
        self.__price = float(price)

    @property
    def price(self) -> float:
        """Getter for private __price attribute."""
        return self.__price

    @price.setter
    def price(self, new_price: float):
        """Setter for private __price attribute, demonstrating validation and data protection."""
        if new_price < 0:
            raise ValueError("Price cannot be negative! Set a valid amount.")
        self.__price = float(new_price)

    @abstractmethod
    def calculate_total_price(self, quantity: int) -> float:
        """Abstract method demonstrating abstraction. Subclasses must implement custom pricing rules."""
        pass

    @abstractmethod
    def get_details(self) -> str:
        """Abstract method for polymorphic string formatting of product details."""
        pass

    def __str__(self) -> str:
        """Dunder method for readable object printing."""
        return f"[{self.id}] {self.name} - ${self.price:.2f} | Category: {self.category}"


class PhysicalProduct(Product):
    """
    Concrete subclass demonstrating INHERITANCE.
    Extends Product by adding physical weight and calculating shipping costs.
    """
    def __init__(self, product_id: int, name: str, price: float, category: str, weight: float, shipping_cost_per_kg: float):
        # Call the parent constructor
        super().__init__(product_id, name, price, category)
        self.weight = float(weight)
        self.shipping_cost_per_kg = float(shipping_cost_per_kg)

    def calculate_total_price(self, quantity: int) -> float:
        """
        POLYMORPHISM in action.
        Overrides the abstract base method to add shipping fees based on weight.
        """
        subtotal = self.price * quantity
        shipping = self.weight * self.shipping_cost_per_kg * quantity
        return subtotal + shipping

    def get_details(self) -> str:
        """
        POLYMORPHISM in action.
        Provides a details representation tailored to physical goods.
        """
        return f"Physical Item | Weight: {self.weight}kg | Shipping: ${self.shipping_cost_per_kg}/kg"


class DigitalProduct(Product):
    """
    Concrete subclass demonstrating INHERITANCE.
    Extends Product for digital downloads with no shipping and instantaneous access.
    """
    def __init__(self, product_id: int, name: str, price: float, category: str, file_size_mb: float, download_url: str):
        super().__init__(product_id, name, price, category)
        self.file_size_mb = float(file_size_mb)
        self.download_url = download_url

    def calculate_total_price(self, quantity: int) -> float:
        """
        POLYMORPHISM in action.
        Overrides the abstract base method. Digital items require no shipping.
        """
        return self.price * quantity

    def get_details(self) -> str:
        """
        POLYMORPHISM in action.
        Provides a details representation tailored to digital goods.
        """
        return f"Digital Item | Size: {self.file_size_mb}MB | URL: {self.download_url}"


class User:
    """
    Standard Class representing a store customer.
    Demonstrates state encapsulation and dictionary storage.
    """
    def __init__(self, username: str, email: str, user_type: str = "Standard"):
        self.username = username
        self.email = email
        self.user_type = user_type  # Standard, Premium
        self.cart = {}              # Dictionary storing {product_id: quantity}
        self.loyalty_points = 0

    def add_to_cart(self, product_id: int, quantity: int):
        self.cart[product_id] = self.cart.get(product_id, 0) + quantity

    def clear_cart(self):
        self.cart = {}
