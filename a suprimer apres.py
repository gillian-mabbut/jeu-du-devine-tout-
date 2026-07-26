import random 
print("LE JEU DU DEVINE TOUT ")
c = input("tu connais les règles ?").strip()
if c == "non":
    print("il va y avoir 5 manches, à chaque fois que tu devines le bon chiffre entier de 1 à 6 tu gagnes 10 point et à la fin il faut avoir le plus de point")
    import random 
m = 1
t = 2 #t est pour la boucle alors que m est pour le nombres de manches
point = 0
p = 0
while t >= 2:
    print("manche n°",m)
    a = random.randint(1,6) 
    b = int(input("Tu penses que c'est quel chiffre ?"))
    print("le nombre était", a) 
    if b > 6:
        print("tu es bête ou quoi ?")
    if b == a:
        point = point + 10
        p = 10
    if b == a - 1 > 0:
        point = point + 5
        p = 5
    if b == a + 1 < 7:
        point = point + 5
        p = 5
    print("tu as gagné", p,"points sur cette manche") 
    t = t + 1
    m = m + 1
    p = 0
    if t == 7:
        break
print("PARTIE FINIE")
print("Tu as eu", point,"sur 50")
if point == 50:
    print("FELITITATION!!")
if point <= 10:
    print("tu n'as vraiment pas eu de chance")




        
