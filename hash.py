# ------------------- FUNCIÓN HASH FNV-1 (32 bits). -------------------
def custom_hash_key(name, last_name):
    key_str = (name + last_name).lower()
    hash_value = 2166136261
    fnv_prime = 16777619

    for char in key_str.encode('utf-8'):
        hash_value = (hash_value * fnv_prime) ^ char
        hash_value = hash_value & 0xFFFFFFFF  # mantener los 32 bits

    return hash_value
