# APUN KA MENU HE OREDER KARO BAHI LOG

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18
        },
        "cost": 100,
    },

    "latte": {
        "ingredients": {
            "water": 200,
            "coffee": 24,
            "milk": 150
        },
        "cost": 150
    },

    "cappuccino": {
        "ingredients": {
            "water": 250,
            "coffee": 24,
            "milk": 100
        },
        "cost": 300
    }
}

# CALCULATES THE CASH OF OWNER 
def cash_counter():
    print("Insert Cash ")


    R_10 = int(input("Insert coin of 10: "))
    R_20 = int(input("Insert note of 20: "))
    R_50 = int(input("Insert note of 50: "))
    R_100 = int(input("Insert note of 100: "))

    cash = (R_10 * 10) + (R_20 * 20) + (R_50 * 50) + (R_100 * 100)
    return cash

# resources ahe maze
water = 5000
milk = 2000
coffee = 1000

# FUNCTION OF ESPRESSO TYPE OF COFFEE AND GIVES REPORT IN DETAIIL 

def espresso():
    global water, coffee
    cost = 100

    print("Water: 50ml")
    print("Coffee: 18")
    print("NO MILK")


    print(f"Cost: {cost}")

    cash = cash_counter()

    if water >= 50 and coffee >= 18:
        if cash >= cost:
            print("Your coffee is processing....")
            change = cash - cost
            water -= 50
            coffee -= 18
            if change > 0:
                print(f"Your change: {change}")
            print("Thanks for your order!")
            print("Come back soon.....")
        else:
            print("Not ENOUGH MONEY.....")
    else:
        print("Sorry for inconvenience, we ran out of ingredients....")

def latte():
    global water, coffee, milk
    cost = 150

    print("Water: 200ml")
    print("Coffee: 24")
    print("Milk: 150ml")


    print(f"Cost: {cost}")
    
    cash = cash_counter()

    if water >= 200 and coffee >= 24 and milk >= 150:
        if cash >= cost:
            print("Your coffee is processing....")
            change = cash - cost
            water -= 200
            coffee -= 24
            milk -= 150
            if change > 0:
                print(f"Your change: {change}")
            print("Thanks for your order!")
            print("Come back soon.....")
        else:
            print("Not ENOUGH MONEY.....")
    else:
        print("Sorry for inconvenience, we ran out of ingredients....")

def cappuccino():
    global water, coffee, milk
    cost = 300

    print("Water: 250ml")
    print("Coffee: 24")
    print("Milk: 100ml")

    
    print(f"Cost: {cost}")

    cash = cash_counter()

    if water >= 250 and coffee >= 24 and milk >= 100:
        if cash >= cost:
            print("Your coffee is processing....")
            change = cash - cost
            water -= 250
            coffee -= 24
            milk -= 100
            if change > 0:
                print(f"Your change: {change}")
            print("Thanks for your order!")
            print("Come back soon.....")
        else:
            print("Not ENOUGH MONEY.....")
    else:
        print("Sorry for inconvenience, we ran out of ingredients....")



# MAIN PROGRAM (ORDER PLS)

order = True
while order:
    Choose = input("What would you like? (espresso/latte/cappuccino/exit): ").lower()

    if Choose == "espresso":
        espresso()
    elif Choose == "latte":
        latte()
    elif Choose == "cappuccino":
        cappuccino()
    elif Choose == "off":
        print("Machine is on maintenance.")
    elif Choose == "exit":
        break
    else:
        print("INVALID CHOICE....")
        break

# COPYRIGHTS 
# MADE BY ANUJ (ASK) DO NOT COPY 
# MADE ESPECIALLY FOR HER ONLY (DON'T KNOW WHO IS HER????)

# ONLY MADE FOR FUN NOT INTENDED TO HURT SOMEONE 
# ENJOY :)D