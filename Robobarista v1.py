# Robobarista
print("Hello, welcome to Big Chungus Coffee, what's your name?")
name = input()

if name == "Zac" or name == "Brandon the Duck":
    print("GET OUT, LOSER!!")
elif name == "Megatron":
    print(
        """Bazooka Protocol Iniaiting, get out or we'll make you,
if you do you'll get one free cup of Dark Energon Roast on the house!"""
    )
# The Dark Energon Roast is an exlcusive coffee only for villians
elif (
    name == "Optimus Prime"
    or name == "Bumblebee"
    or name == "Cyclops"
    or name == "Jean"
    or name == "Professor X"
    or name == "Beast"
    or name == "Jubilee"
    or name == "Ironhide"
    or name == "Big Chungus"
    or name == "Wolverine"
    or name == "Arcee"
    or name == "Wheeljack"
    or name == "Rogue"
    or name == "Gambit"
    or name == "Sqweeks"
    # We treat our mascot and founder of Big Chungus coffee very well, it's also company policy!
):
    print(
        "Ah nice to see you",
        name,
    )
    print("What do you want, everything is on the house")
    menu = """
Brown Coffee
Quad Shot Espresso
Decaf
Big Chungus Deluxe
X-Espresso
Energon Latte
VIP Coffee Deluxe Ultra Max
Triple Shot Canadian Espresso"""
    # The VIP Coffe Deluxe Ultra Max is only for VIPs.
    print(
        "This is our menu, we have",
        menu,
    )
    order = input()
    print("Ah yes, your", order, "will be coming right up")
    import time

    print("...")
    time.sleep(1)

    print("Here's your", order, "ENJOY", name, "!")
else:
    print(
        "Ah what a nice name,",
        name,
    )
    menu = """
Brown Coffee
Quad Shot Espresso
Decaf
Big Chungus Deluxe
X-Espresso
Energon Latte."""
    print(
        "What would you like from our menu, we have",
        menu,
    )
    order = input()
    print("Ah yes, you'll", order, "will be coming right up")
    import time

    print("...")
    print("...")
    time.sleep(10)
    print("Sir your", order, "is ready, Enjoy!")
    print("Goodbye,", name, "!")
