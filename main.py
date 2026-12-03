"""
First Project -- main.py

Steven, Salma, Ethil

A text-based shopping simulator where the user spends a fixed budget and
can gamble on lottery tickets.
"""


from items import Item, LotteryTicket, build_shop, Colors

# Kept as a named constant so the starting budget can be changed in one place.
STARTING_BUDGET = 15.00


def print_receipt(shopping_cart: list[Item], cart_total: float, user_budget: float) -> None:
    """Display the final receipt, with the leftover budget shown as change."""
    print("")
    print(Colors.text_color("--- Receipt ---", Colors.BRIGHT_BLUE))
    for i, item in enumerate(shopping_cart):
        print(f"[{i + 1}] {item}")
    print(Colors.text_color("---         ---",Colors.BRIGHT_BLUE))
    print(f"Your total is {Colors.text_color(f'${cart_total:.2f}',Colors.YELLOW)}")
    print(f"Your change is {Colors.text_color(f'${user_budget:.2f}',Colors.YELLOW)}")
    print(Colors.text_color("---------------",Colors.BRIGHT_BLUE))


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
            user_choice = int(input(Colors.text_color("\nType the number of the selection you would like to make: ", Colors.ORANGE)))
        except ValueError, IndexError:
            print(Colors.text_color("\nTry typing in a valid answer please!\n", Colors.RED))
            continue

        if user_choice < lowest_choice or user_choice > num_options:
            print(Colors.text_color("\nThat is not an option! Try that again please!\n", Colors.RED))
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
        print(Colors.text_color("\nWhat item would you like?\n", Colors.BRIGHT_BLUE))
        print("[0] Go Back")
        for i, item in enumerate(category_items):
            print(f"[{i + 1}] {item.menu_line()}") # Changed to menu_line() method

        item_index: int = call_user_input(len(category_items), True)

        if item_index == -1:
            return None, user_budget


        chosen_item: Item = category_items[item_index]

        if not chosen_item.is_available():
            print(Colors.text_color(f"Sorry, {chosen_item.name} is sold out!\n", Colors.RED))
            continue
        elif user_budget < chosen_item.price:
            print(Colors.text_color(f"\nYou can't afford that! You only have ${user_budget:.2f}!", Colors.RED))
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
        print(Colors.text_color("\nYou have a ticket!! Would you like to redeem it?", Colors.GREEN))
        redeem_choice = input(Colors.text_color("\nType here (Yes/No): ", Colors.ORANGE))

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
                print(Colors.text_color(f"Congrats! You won ${winnings} from a {item.name}!!", Colors.GREEN))
                break

    return cart_total, user_budget


def pre_checkout(cart_total: float, user_budget: float, shopping_cart: list[Item]) -> bool:
    """
    Show the cart so far and ask whether the user wants to keep shopping.

    Returns True to keep shopping, or False to head to the receipt.
    """
    print("")
    print(Colors.text_color("--- SHOPPING LIST ---", Colors.BRIGHT_BLUE))
    # Reference for enumerate: https://realpython.com/python-enumerate/
    for i, item in enumerate(shopping_cart):
        print(f"[{i + 1}] {item}")
    print(Colors.text_color("------        -------", Colors.BRIGHT_BLUE))
    print(Colors.text_color(f"Your total is ${cart_total:.2f}", Colors.YELLOW))
    print(Colors.text_color(f"You have ${user_budget:.2f} left", Colors.YELLOW))
    print(Colors.text_color("---------------------", Colors.BRIGHT_BLUE))

    while True:
        print(Colors.text_color("\nWould you like to purchase something else? (Yes/No)", Colors.ORANGE))
        shop_again = input(Colors.text_color("type here: ",Colors.ORANGE)).lower()
        print("")
        if shop_again == "no":
            return False
        if shop_again == "yes":
            return True
        print(Colors.text_color("\nTry typing that again please!\n",  Colors.RED))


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

    print(Colors.text_color("\nWelcome to Slow Way!\n", Colors.ORANGE))

    shop_items: dict[str, list[Item]] = build_shop()  # Create the shop's default items and prices

    while is_shopping:
        print(f"Looks like you have a budget of {Colors.text_color(f'${user_budget:.2f}',Colors.YELLOW)}!")
        print(Colors.text_color("\nWhat are you looking for today?\n", Colors.BRIGHT_BLUE))

        
        chosen_category: list[Item] = stage_1(shop_items)

        chosen_item, user_budget = stage_2(chosen_category, user_budget)
        if chosen_item is None:
            continue

        shopping_cart.append(chosen_item)
        cart_total += chosen_item.price

        cart_total, user_budget = gambling(shopping_cart, cart_total, user_budget)
        is_shopping = pre_checkout(cart_total, user_budget, shopping_cart)

    print_receipt(shopping_cart, cart_total, user_budget)
    print(Colors.text_color("Thanks for shopping at Slow Way!\n", Colors.ORANGE))


if __name__ == "__main__":
    main()
