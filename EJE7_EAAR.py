
# Retro Alimentacion GA2
# EAAR
peso = input("¿Cuál es tu peso en kg? ")
estatura = input("¿Cuál es tu estatura en metros?")
imc = round (float(peso)/float(estatura) ** 2,2)
print("Tu indice de masa corporal es " + str(imc))