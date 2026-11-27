def pair(x):
 if x%2 == 0:
    return ("Le nombre est pair")
 else:
     return ("Le nombre est impair")

# Programme principal testant la fonction Pair#

if __name__ == '__main__':
 val = int(input("Saisir un entier: "))
 if pair(val):
    print("{} est un nombre … ".format(val))
 else:
    print("{} est un nombre impair".format(val))

