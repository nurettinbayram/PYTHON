from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

menu = Menu()
coffee_maker = CoffeeMaker()
money_machine=MoneyMachine()
while True:
    inp = input("Enter your order? : ").lower()
    if inp == 'report':
        coffee_maker.report()
    else:
        order_item = menu.find_drink(inp)
        insert_money = money_machine.process_coins()
        if insert_money >= order_item.cost and coffee_maker.is_resource_sufficient(order_item):
            coffee_maker.make_coffee(order_item)
