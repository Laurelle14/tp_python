import math

 #1-calcul du discriminant
def delta(a, b, c):
    return b**2 - 4*a*c

  #calcul du nombre de solution
def NombreRacine(a, b, c):
    d = delta(a, b, c)
    if d > 0:
        return 2
    elif d == 0:
        return 1
    else:
        return 0
    
#affiche le nombre de solution
def AfficheNombreRacine(a, b, c):
    nb = NombreRacine(a, b, c)
    if nb == 2:
        print("Il y a 2 solutions réelles.")
    elif nb == 1:
        print("Il y a 1 solution réelle.")
    else:
        print("Il n'y a pas de solution réelle.")
        
#calcul des racines de l'equation
def Racine1(a, b, c):
    d = delta(a, b, c)
    if d >= 0:
        return (-b - math.sqrt(d)) / (2 * a)
    else:
        return None

def Racine2(a, b, c):
    d = delta(a, b, c)
    if d > 0:
        return (-b + math.sqrt(d)) / (2 * a)
    else:
        return None

# 2- convertion de temps en seconde
def conversion_temps(h, m, s):
    return h * 3600 + m * 60 + s
print(conversion_temps(1, 0, 2) ,"secondes")

# 3- Exemple pour le temps écoulé
t1 = conversion_temps(2, 30, 0)
t2 = conversion_temps(3, 45, 30)
temps_ecoule = abs(t2 - t1) #en valeur absolue
print("Temps écoulé est:", temps_ecoule, "secondes")

# 4- conversion distance en mètre
def conversion_distance(km, m, cm):
    return km * 1000 + m + cm / 100
print(conversion_distance(10, 20, 5))

# convertion de la vitesse en m/s
def vitesse(km, m, cm, h, mn, s):
    distance_m = conversion_distance(km, m, cm)
    temps_s = conversion_temps(h, mn, s)
    if temps_s == 0:
        return None 
    return distance_m / temps_s
print(vitesse(10, 20, 30, 2, 30, 40), "m/s")


