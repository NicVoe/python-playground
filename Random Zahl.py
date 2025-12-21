from random import randint
zahl = randint(1, 100)
print(zahl)

raten =  int(input("Nenne mir eine Zahl von 1 bis 100."))

while zahl != raten:
        raten = int(input("Versuchen sie es bitte nochmal!"))

print("Glückwunsch, Sie haben die richtige zahl erraten!")