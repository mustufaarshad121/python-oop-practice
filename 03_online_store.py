class OutOfStockError(Exception):
    """Raised when the requested quantity exceeds available stock."""


class Product:
    def __init__(self, name: str, price: float, stock: int) -> None:
        if not Product.is_valid_price(price):
            raise ValueError("Price must be a positive number")
        if stock < 0:
            raise ValueError("Stock cannot be negative")
        self.name = name
        self.price = price
        self.stock = stock

    @staticmethod
    def is_valid_price(price: float) -> bool:
        return isinstance(price, (int, float)) and price > 0

    @classmethod
    def from_dict(cls, data: dict) -> "Product":
        return cls(data["name"], data["price"], data["stock"])


class Cart:
    def __init__(self) -> None:
        self._items: dict[str, list] = {}  # name -> [product, quantity]

    def add(self, product: Product, qty: int) -> None:
        if qty <= 0:
            raise ValueError("Quantity must be positive")

        current = self._items[product.name][1] if product.name in self._items else 0
        if current + qty > product.stock:
            raise OutOfStockError(
                f"Only {product.stock} {product.name}(s) in stock; "
                f"{current} already in cart"
            )

        if product.name in self._items:
            self._items[product.name][1] += qty
        else:
            self._items[product.name] = [product, qty]

    def remove(self, name: str) -> None:
        if name not in self._items:
            raise KeyError(f"{name} is not in the cart")
        del self._items[name]

    def total(self) -> float:
        return sum(product.price * qty for product, qty in self._items.values())


if __name__ == "__main__":
    laptop = Product("Laptop", 1000, 5)
    mouse = Product.from_dict({"name": "Mouse", "price": 25, "stock": 10})

    cart = Cart()
    cart.add(laptop, 2)
    cart.add(mouse, 4)
    cart.add(mouse, 1)  # same product again -> quantity becomes 5
    print(f"Total: {cart.total():.2f}")  # 2125.00

    cart.remove("Mouse")
    print(f"Total after remove: {cart.total():.2f}")  # 2000.00

    try:
        cart.add(laptop, 10)  # 2 in cart + 10 > stock of 5
    except OutOfStockError as e:
        print(f"OutOfStockError: {e}")

    try:
        Product("Bad", -5, 3)
    except ValueError as e:
        print(f"ValueError: {e}")

    print(Product.is_valid_price(10), Product.is_valid_price(-1))  