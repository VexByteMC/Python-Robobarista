# Robobarista
import time

print("Hello, welcome to Big Chungus Coffee, what's your name?")
name = input().strip().lower()

if name == "zac" or name == "brandon the duck":
    print("GET OUT, LOSER!!")
elif name == "megatron":
    print(
        """Bazooka Protocol Iniaiting, get out or we'll make you,
if you do you'll get one free cup of Dark Energon Roast on the house!"""
    )
# The Dark Energon Roast is an exlcusive coffee only for villians
elif (
    name == "optimus prime"
    or name == "bumblebee"
    or name == "cyclops"
    or name == "jean grey"
    or name == "professor x"
    or name == "beast"
    or name == "jubilee"
    or name == "ironhide"
    or name == "big chungus"
    or name == "wolverine"
    or name == "arcee"
    or name == "wheeljack"
    or name == "rogue"
    or name == "gambit"
    or name == "sqweeks"
    or name == "ryland grace"
    or name == "rocky"
    # We treat our mascot and founder of Big Chungus coffee very well, it's also company policy!
):
    print(
        "Ah nice to see you",
        name.title(), ",you're a VIP"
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
    print("Ah yes, your", order, "will be coming right up")


    print("...")
    print("...")
    time.sleep(10)
    print("Sir your", order, "is ready, Enjoy!")
    print("Goodbye,", name, "!")
