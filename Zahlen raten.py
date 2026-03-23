import random

#1 Computer wählt eine Zahl
geheimnis = random.randint(1, 100)
versuche = 0

print("ich habe mir eine Zahl zwischen 1 und 100 ausgedacht")

while True:
    try:
        raten = int(input("Nenne eine Zahl zwischen 1 und 100"))
        versuche += 1

        if raten < geheimnis:
            print("Zahl ist zu niedrig")
        elif raten > geheimnis:
            print("Zahl ist zu hoch")
        else:
            print(f"Treffer! Du hast die {geheimnis} in {versuche} Versuchen erraten.")
            break

    except ValueError:
        print("Bitte Zahl zwischen 1 und 100 eingeben")
