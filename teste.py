import datetime
# Exercice 2 : Calculs avec les dates
# Ajouter 7 jours à la date actuelle et afficher le résultat.
dateActuelle = datetime.datetime.now()
print(dateActuelle)
print()

from datetime import timedelta
dateFuture = dateActuelle + timedelta(days=7)
print("date future est :\n", dateFuture)
print()
# Calculer la différence entre deux dates et afficher le nombre de jours.
ancienDate = datetime.datetime(2006, 2, 11)
difference = dateActuelle - ancienDate
print("la difference est : \n ", difference)
print()



