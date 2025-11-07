from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

my_coffee_maker = CoffeeMaker() # create an instance of CoffeeMaker
my_money_machine = MoneyMachine() # create an instance of MoneyMachine
my_menu = Menu() # create an instance of Menu

machine_on = True

while machine_on:
    drinks_options = my_menu.get_items()
    user_choice = input(f"What would you like? ({drinks_options}): ")
    
    if user_choice == "off":
        print("Turning off the coffee machine. Goodbye!")
        machine_on = False
    elif user_choice == "report":
        my_coffee_maker.report()
        my_money_machine.report()
    else:
        drink = my_menu.find_drink(user_choice)
        if drink:
            if my_coffee_maker.is_resource_sufficient(drink):
                if my_money_machine.make_payment(drink.cost):
                    my_coffee_maker.make_coffee(drink)
                    
    