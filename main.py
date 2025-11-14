from typing import Optional, Dict, Tuple

from hash import custom_hash_key
from huffman import codificar, decodificar
from rsa import generate_keys, encrypt, decrypt


# ==========================
# Variables globales de estado
# ==========================

original_message: str = ""

message_hash: Optional[int] = None

compressed_bits: str = ""
huffman_codes: Optional[Dict] = None

public_key: Optional[Tuple[int, int]] = None
private_key: Optional[Tuple[int, int]] = None

signature: Optional[list] = None

transmission_packet: Optional[Dict] = None

verification_result: Optional[str] = None
received_message: str = ""


# ==========================
# Funciones auxiliares
# ==========================

def init_rsa_keys() -> None:
    """Genera un par de claves RSA simples."""
    global public_key, private_key

    p = 61
    q = 53
    public_key, private_key = generate_keys(p, q)


def compute_fnv1_hash(message: str) -> int:
    """Calcula el hash FNV1 usando tu implementación."""
    return custom_hash_key(message, "")


def input_message() -> None:
    """Opción 1: ingresar mensaje."""
    global original_message, message_hash, compressed_bits, huffman_codes
    global signature, transmission_packet, verification_result, received_message

    original_message = input("Ingrese el mensaje de texto: ")

    # Resetear estado anterior
    message_hash = None
    compressed_bits = ""
    huffman_codes = None
    signature = None
    transmission_packet = None
    verification_result = None
    received_message = ""

    print("Mensaje almacenado correctamente.")


def calculate_hash() -> None:
    """Opción 2: calcular hash fnv1."""
    global message_hash

    if not original_message:
        print("Primero debe ingresar un mensaje.")
        return

    message_hash = compute_fnv1_hash(original_message)
    print(f"Hash FNV-1 del mensaje: {message_hash}")


def compress_message() -> None:
    """Opción 3: compresión con Huffman."""
    global compressed_bits, huffman_codes

    if not original_message:
        print("Primero debe ingresar un mensaje.")
        return

    bits, codes = codificar(original_message)
    compressed_bits = bits
    huffman_codes = codes

    print("\n=== COMPRESIÓN ===")
    print(f"Tamaño original: {len(original_message)} caracteres")
    print(f"Tamaño comprimido: {len(bits)} bits")
    print(f"Bits comprimidos:\n{bits}")


def sign_hash_with_rsa() -> None:
    """Opción 4: firmar hash con RSA."""
    global signature

    if message_hash is None:
        print("Debe calcular el hash primero.")
        return

    if private_key is None:
        print("Las claves RSA no están inicializadas.")
        return

    d, n = private_key
    signature = encrypt(str(message_hash), d, n)

    print("\n=== FIRMA DIGITAL ===")
    print(f"Firma generada: {signature}")
    print(f"Clave pública: {public_key}")
    print(f"Clave privada: {private_key}")


def simulate_sending() -> None:
    """Opción 5: simular envío."""
    global transmission_packet

    if not compressed_bits or huffman_codes is None:
        print("Debe comprimir el mensaje primero.")
        return

    if signature is None:
        print("Debe firmar el hash primero.")
        return

    transmission_packet = {
        "compressed_bits": compressed_bits,
        "codes": huffman_codes,
        "signature": signature,
        "public_key": public_key
    }

    print("\n=== ENVÍO SIMULADO ===")
    print("Paquete preparado (mensaje comprimido + firma + clave pública).")
    print("La clave privada NO se envía.")


def decompress_and_verify() -> None:
    """Opción 6: descomprimir y verificar autenticidad."""
    global received_message, verification_result

    if transmission_packet is None:
        print("Aún no se ha enviado ningún mensaje.")
        return

    comp = transmission_packet["compressed_bits"]
    codes = transmission_packet["codes"]
    sig = transmission_packet["signature"]
    pub = transmission_packet["public_key"]

    # 1. Descomprimir mensaje
    received_message = decodificar(comp, codes)

    # 2. Recalcular hash
    recalculated_hash = compute_fnv1_hash(received_message)

    # 3. Verificar firma con clave pública
    e, n = pub
    signed_hash_str = decrypt(sig, e, n)

    try:
        signed_hash_int = int(signed_hash_str)
    except ValueError:
        signed_hash_int = None

    print("\n=== VERIFICACIÓN ===")
    print(f"Mensaje recibido: {received_message}")
    print(f"Hash recalculado: {recalculated_hash}")
    print(f"Hash de la firma: {signed_hash_int}")

    if signed_hash_int == recalculated_hash:
        verification_result = "autentico"
        print("MENSAJE AUTÉNTICO Y NO MODIFICADO.")
    else:
        verification_result = "alterado"
        print("MENSAJE ALTERADO O FIRMA NO VÁLIDA.")


def show_authenticity() -> None:
    """Opción 7: mostrar si es auténtico o alterado."""
    if verification_result is None:
        print("Debe verificar primero (opción 6).")
        return

    print("Resultado de verificación:", verification_result)


def print_menu():
    """Menú principal."""
    print("\n===== MENSAJES SEGUROS =====")
    print("1. Ingresar mensaje")
    print("2. Calcular hash fnv1")
    print("3. Comprimir mensaje")
    print("4. Firmar el hash con RSA")
    print("5. Simular envío")
    print("6. Descomprimir y verificar firma")
    print("7. Mostrar autenticidad")
    print("8. Salir")


def main():
    init_rsa_keys()

    while True:
        print_menu()
        option = input("Seleccione una opción: ")

        if option == "1":
            input_message()
        elif option == "2":
            calculate_hash()
        elif option == "3":
            compress_message()
        elif option == "4":
            sign_hash_with_rsa()
        elif option == "5":
            simulate_sending()
        elif option == "6":
            decompress_and_verify()
        elif option == "7":
            show_authenticity()
        elif option == "8":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
