def max(x,y,z):
    max_val = 0
    if x>max_val:
        max_val = x
        if y > max_val:
            max_val = x
            if z > max_val:
                max_val = x
    return max_val

if __name__ == '__main__':
    x = int(input("Saisir un entier: "))
    y = int(input("Saisir un entier: "))
    z = int(input("Saisir un entier: "))
    print("La valeur max est :",max)