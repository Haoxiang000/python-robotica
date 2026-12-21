ordenes = ["adelante", "izquierda", "adelante", "derecha", "izquierda", "derecha", "adelante", "izquierda"]

izquierdas = 0
derechas = 0

for orden in ordenes:
    if(orden == "izquierda"):
        izquierdas += 1
    if(orden == "derecha"):
        derechas += 1
print(izquierdas)
print(derechas)