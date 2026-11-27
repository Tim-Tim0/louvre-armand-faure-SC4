def avancer_pas(deb,fin,pas):
 i = deb
 while i < fin:
  print(i)
  i = i + pas

if __name__ == '__main__':
 print(avancer_pas(3,10,2))