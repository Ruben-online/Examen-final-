def codificar(texto):
    if not texto:
        return "", {}

    # 1) Contar las frecuencias
    frec = {}
    for ch in texto:
        frec[ch] = frec.get(ch, 0) + 1

    # 2) Nodos iniciales como tuplas
    nodos = [(ch, f, None, None) for ch, f in frec.items()]

    if len(nodos) == 1:
        unica = nodos[0][0]
        codigos = {unica: "0"}
        return "".join(codigos[c] for c in texto), codigos

    # 3) Construir el arbol
    def clave(n):  # n = (char, freq, L, R)
        etiqueta = n[0] if n[0] is not None else "{"
        return (n[1], 0 if n[0] is not None else 1, etiqueta)

    while len(nodos) > 1:
        nodos.sort(key=clave)
        izq = nodos.pop(0)
        der = nodos.pop(0)
        padre = (None, izq[1] + der[1], izq, der)
        nodos.append(padre)

    raiz = nodos[0]

    # 4) Asignacion de codigo Huffman
    codigos = {}
    def recorrer(nodo, pref):
        ch, _, L, R = nodo
        if ch is not None:
            codigos[ch] = pref or "0"
            return
        recorrer(L, pref + "0")
        recorrer(R, pref + "1")

    recorrer(raiz, "")

    # 5) Codificar el mensaje
    bits = "".join(codigos[c] for c in texto)
    return bits, codigos


def frecuencias(texto):
    f = {}
    for ch in texto:
        f[ch] = f.get(ch, 0) + 1
    return f

# Decodificar
def decodificar(bits, codigos):
    inv = {v: k for k, v in codigos.items()}
    salida, buf = [], ""
    for b in bits:
        buf += b
        if buf in inv:
            salida.append(inv[buf])
            buf = ""
    return "".join(salida)


# Prueba
msg = "banana"
bits, tabla = codificar(msg)

print("Texto original: ", msg)
print("Frecuencias:   ", frecuencias(msg))
print("Códigos:       ", tabla)
print("Codificado:    ", bits)
print("Decodificado:  ", decodificar(bits, tabla))
