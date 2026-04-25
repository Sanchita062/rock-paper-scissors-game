# made by Sanchita

import random

print("R P S Game")

ops = ["r", "p", "s"]

while True:
    u = input("\nr/p/s or x to exit: ").lower()

    if u == "x":
        print("bye")
        break

    if u not in ops:
        print("wrong input")
        continue

    c = random.choice(ops)
    print("comp:", c)

    if u == c:
        print("tie")

    elif (u == "r" and c == "s") or \
         (u == "p" and c == "r") or \
         (u == "s" and c == "p"):
        print("you win")

    else:
        print("comp wins")
        