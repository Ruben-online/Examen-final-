# Funcion para calcular el MCD (máximo común divisor)
def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a

# Funcion para calcular el totiente de Euler y los numeros coprimos
def euler_totient(n):
    coprimes = []  # Lista de numeros coprimos con n
    for i in range(1, n):
        if gcd(i, n) == 1:
            coprimes.append(i)
    return len(coprimes), coprimes

# Funcion para calcular el inverso modular
def mod_inverse(e, phi):
    for d in range(2, phi):
        if (d * e) % phi == 1:
            return d
    return None

# Funcion para generar las claves RSA
def generate_keys(p, q):
    n = p * q
    phi = (p - 1) * (q - 1)

    # Buscar un numero e coprimo con phi (mayor que 1)
    _, coprimes = euler_totient(phi)
    e = None
    for num in coprimes:
        if gcd(num, phi) == 1 and num > 1:  # <-- Se evita usar e = 1
            e = num
            break

    # Calcular la clave privada d
    d = mod_inverse(e, phi)
    return (e, n), (d, n)

# Encriptar texto con la clave publica
def encrypt(text, e, n):
    encrypted = [pow(ord(char), e, n) for char in text]
    return encrypted

# Desencriptar texto con la clave privada
def decrypt(encrypted_text, d, n):
    decrypted = ''.join([chr(pow(char, d, n)) for char in encrypted_text])
    return decrypted
