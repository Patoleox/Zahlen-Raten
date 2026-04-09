import random

class Spielen:
    def __init__(self):
        self.geheimnis = random.randint(1, 100)
        self.versuche = 0

    def starten(self):
        return int(input("Nenne eine Zahl zwischen 1 und 100: "))

class ZahlenRaten(Spielen):

    def spielen(self):
        print("ich habe mir eine Zahl zwischen 1 und 100 ausgedacht")
        pass
        while True:
            try:
                zahl = self.starten()
                self.versuche += 1
                if zahl < self.geheimnis:
                    print("Zahl ist zu niedrig")
                elif zahl > self.geheimnis:
                    print("Zahl ist zu hoch")
                else:
                    print(f"Treffer! Du hast die {self.geheimnis} in {self.versuche} Versuchen erraten.")
                    break
            except ValueError:
                print("Bitte Zahl zwischen 1 und 100 eingeben")
        pass


spiel = ZahlenRaten()
spiel.spielen()