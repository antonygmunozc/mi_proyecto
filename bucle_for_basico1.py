print ("ejercicio básico 1:")
for i in range(101):
    print(i)

print("mulltiples de 2:")
for i in range(2,501,2):
    print(i)

print("contando vanila ice:")
for i in range(101):
    if i % 10 == 0:
        print("baby")
    elif i % 5 == 0:
        print("ice ice")
    else:
        print(i)

print("regresame al 3:")
for i in range(2024,0,-3):
    print(i)

print("contador dinamico:")
numInicial = 11
numFinal = 100
multiplo = 8

for i in range (numInicial, numFinal + 1):
    if i % multiplo == 0:
        print(i)

print("fin de la actividad")