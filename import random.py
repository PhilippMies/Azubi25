import random


zufallszahl = random.randint(0, 1000)

versuche = 20  

while True:
    zahl = int(input("Gib eine Zahl zwischen 0 und 1000 ein: "))
    versuche -= 1

    if zahl > zufallszahl:
        print("Die gesuchte Zahl ist kleiner.")
    elif zahl < zufallszahl:
        print("Die gesuchte Zahl ist größer.")
    else:
        print(f"Richtig! Du hast die Zahl nach {versuche} Versuch(en) erraten.")
        break

