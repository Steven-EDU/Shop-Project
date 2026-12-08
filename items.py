"""
First Project -- items.py

Steven, Salma, Ethil

Holds the classes for the items sold at Slow Way and the function that
builds the shop's catalog. main.py imports everything it needs from here.
"""

import random
import os

if os.name == "nt":
    os.system("color")


class Item:
    """A product the shop sells, with a price and a limited stock."""

    def __init__(self, name: str, price: float, stock: int) -> None:
        """Create an item with a name, price, and stock"""
        self.name: str = name
        self.price: float = price
        self.stock: int = stock

    def is_available(self) -> bool:
        """Returns True if 'item' is in stock"""
        return self.stock > 0

    def buy(self) -> None:
        """
        Checks if stock is available and takes one of this item off the shelf
        """
        if not self.is_available():
            raise ValueError(f"{self.name} is sold out")
        self.stock -= 1
        print(Colors.text_color(f"\nYou bought a {self.name} for ${self.price:.2f}!", Colors.GREEN))

    def menu_line(self) -> str:
        """
        Return the menu text for this item for the print loop
        """
        if self.is_available():
            stock_text =  Colors.text_color(f"{self.stock} left", Colors.GREEN)
        else:
            stock_text = Colors.text_color("SOLD OUT", Colors.RED)
        return f"${self.price:.2f} for {self.name} ({stock_text})"
    
    def __str__(self) -> str:
        """Show the item as just its name"""
        return self.name




class LotteryTicket(Item):
    """An Item that can be redeemed for a random cash prize"""

    def redeem(self) -> int:
        """Return the winnings: a random whole dollar amount, $0 up to 5x the price"""
        return random.randint(0, int(self.price * 5))




def build_shop() -> dict[str, list[Item]]:
    """
    Create every item in the shop and group them by category

    Returns a dictionary mapping each category name to its list of items
    
    Default stock
    """
    return {
        "Snacks": [
            Item("Chips", 2.50, 1),
            Item("Cookies", 3.20, 3),
            Item("Pretzels", 2.48, 4),
            Item("Candy Bar", 1.25, 5),
        ],
        "Food": [
            Item("Milk", 2.87, 3),
            Item("Bread", 1.82, 4),
            Item("Eggs", 3.89, 0),
            Item("Bananas", 1.49, 5),
        ],
        "Drinks": [
            Item("Water", 1.00, 5),
            Item("Juice", 1.50, 4),
            Item("Soda", 2.15, 4),
            Item("Coffee", 2.75, 3),
        ],
        "Lottery Ticket": [
            LotteryTicket("$5 Ticket", 5.00, 3),
            LotteryTicket("$10 Ticket", 10.00, 2),
            LotteryTicket("$100 Ticket", 100.00, 1),
        ],
    }

class Colors:
    """
    color sequences
    https://sentry.io/answers/print-colored-text-to-terminal-with-python/
    https://stackoverflow.com/questions/287871/how-do-i-print-colored-text-to-the-terminal/65238905#65238905
    https://talyian.github.io/ansicolors/
    """
    RED = '\033[31m'
    GREEN = '\033[32m'
    BRIGHT_BLUE = '\033[94m'
    YELLOW = '\033[33m'
    RESET = "\033[0m"
    ORANGE ='\033[38;5;208m'
    @staticmethod
    def text_color(text: str, color: str)-> str:
        """Colors the string"""
        return f"{color}{text}{Colors.RESET}"
