edad, dinero = 16, 12
if edad >= 18:
    print("Recomendación: Drama o Suspenso")
elif edad >= 12:
    if dinero >= 10: print("Recomendación: Acción (con palomitas)")
    else: print("Recomendación: Aventura")
else:
    print("Recomendación: Animación")