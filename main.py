"""
First Project -- main.py

Steven, Salma, Ethil

A text-based shopping simulator where the user spends a fixed budget and
can gamble on lottery tickets.
"""


from items import Item, LotteryTicket, build_shop

# Kept as a named constant so the starting budget can be changed in one place.
STARTING_BUDGET = 15.00


def print_receipt(shopping_cart: list[Item], cart_total: float, user_budget: float) -> None:
    """Display the final receipt, with the leftover budget shown as change."""
    print("")
    print("--- Receipt ---")
    for i, item in enumerate(shopping_cart):
        print(f"[{i + 1}] {item}")
    print("---         ---")
    print(f"Your total is ${cart_total:.2f}")
    print(f"Your change is ${user_budget:.2f}")
    print("---------------")


def call_user_input(num_options: int, can_go_back: bool) -> int:
    """
    Ask the user for a menu number until they enter a valid one.

    num_options is how many items the menu lists, and can_go_back says
    whether 0 ("Go Back") is a valid choice.
    """
    # The first menu has nothing to go back to, so 0 is only valid when:
    if can_go_back:
        lowest_choice = 0
    else:
        lowest_choice = 1

    while True:
        # int() raises ValueError on anything that isn't a whole number, so
        # catching it keeps a typo from crashing the program.
        try:
            user_choice = int(input("Type the number of the selection you would like to make: "))
        except ValueError, IndexError:
            print("\nTry typing in a valid answer please!\n")
            continue

        if user_choice < lowest_choice or user_choice > num_options:
            print("\nThat is not an option! Try that again please!\n")
            continue

        # Allows the input to be used as an index
        return user_choice - 1


def stage_1(shop_items: dict[str, list[Item]]) -> list[Item]:
    """
    Let the user pick a store category.

    Returns that category's items and prices
    """
    for i, category in enumerate(shop_items):
        print(f"[{i + 1}] {category}")

    category_index: int = call_user_input(len(shop_items), False)

    category_list = list(shop_items.keys())
    category_name = category_list[category_index]
    # Doing the logic here and returning a dictionary helps streamline future code

    return shop_items[category_name]


def stage_2(
    category_items: list[Item], user_budget: float) -> tuple[Item | None, float]:
    """
    Let the user pick an item from a category and pay for it.

    Returns the item name, its price, and the remaining budget. The name is
    None (and the budget unchanged) if the user went back.
    """
    while True:
        print("What item would you like?")
        print("[0] Go Back")
        for i, item in enumerate(category_items):
            print(f"[{i + 1}] {item.menu_line()}") # Changed to menu_line() method

        item_index: int = call_user_input(len(category_items), True)

        if item_index == -1:
            return None, user_budget


        chosen_item: Item = category_items[item_index]

        if not chosen_item.is_available():
            print(f"Sorry, {chosen_item.name} is sold out!\n")
            continue
        elif user_budget < chosen_item.price:
            print(f"You can't afford that! You only have ${user_budget:.2f}!")
            continue
        else:
            chosen_item.buy()
            user_budget = user_budget - chosen_item.price
            return chosen_item, user_budget


def gambling(
    shopping_cart: list[Item], 
    cart_total: float, 
    user_budget: float
) -> tuple[float, float]:
    """
    Offer to redeem any lottery tickets in the cart.

    Redeemed tickets are removed from the cart and its price is taken off the total.
    The prize is added to the budget. 
    
    Returns the updated total and budget.
    """
    # Looping over ticket_prices (instead of checking for each ticket by name) 
    # means a new ticket added to the shop works here automatically.
    # isinstance source: https://youtu.be/7hQhEoMyB04
    # Used as a type checker and searching method to find tickets
    while any(isinstance(item, LotteryTicket) for item in shopping_cart):
        print("You have a ticket!! Would you like to redeem it?")
        redeem_choice = input("Type here (Yes/No): ")

        if redeem_choice.lower() != "yes":
            break

        # Checks one ticket at a time, using class inheritance instead of name
        for item in shopping_cart:
            if isinstance(item, LotteryTicket):
                shopping_cart.remove(item)
                winnings = item.redeem()

                cart_total -= item.price
                user_budget += winnings
                print("")
                print(f"Congrats! You won ${winnings} from a {item.name}!!")
                break

    return cart_total, user_budget


def pre_checkout(cart_total: float, user_budget: float, shopping_cart: list[Item]) -> bool:
    """
    Show the cart so far and ask whether the user wants to keep shopping.

    Returns True to keep shopping, or False to head to the receipt.
    """
    print("")
    print("--- SHOPPING LIST ---")
    # Reference for enumerate: https://realpython.com/python-enumerate/
    for i, item in enumerate(shopping_cart):
        print(f"[{i + 1}] {item}")
    print("---         ---")
    print(f"Your total is ${cart_total:.2f}")
    print(f"You have ${user_budget:.2f} left")
    print("---------------------")

    while True:
        print("Would you like to purchase something else? (Yes/No)")
        shop_again = input("type here: ").lower()
        print("")
        if shop_again == "no":
            return False
        if shop_again == "yes":
            return True
        print("\nTry typing that again please!\n")


def main() -> None:
    """
    Run the shopping program.

    Holds the shop's items and prices and loops through the menus until
    the user is done shopping.
    """


    cart_total: float = 0.0
    shopping_cart: list[Item] = [] # Holds Items instead of names
    user_budget: float = STARTING_BUDGET
    is_shopping: bool = True

    print("Welcome to Slow Way!\n")

    shop_items: dict[str, list[Item]] = build_shop()  # Create the shop's default items and prices

    while is_shopping:
        print(f"Looks like you have a budget of ${user_budget:.2f}!")
        print("What are you looking for today?")

        
        chosen_category: list[Item] = stage_1(shop_items)

        chosen_item, user_budget = stage_2(chosen_category, user_budget)
        if chosen_item is None:
            continue

        shopping_cart.append(chosen_item)
        cart_total += chosen_item.price

        cart_total, user_budget = gambling(shopping_cart, cart_total, user_budget)
        is_shopping = pre_checkout(cart_total, user_budget, shopping_cart)

    print_receipt(shopping_cart, cart_total, user_budget)
    print("Thanks for shopping at Slow Way!")


if __name__ == "__main__":
    main()
