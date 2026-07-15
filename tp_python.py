import hashlib
import base64

# ---------- 1. Hachage SHA512 ----------
mot_de_passe = "monMotDePasse".encode()

hash_bytes = hashlib.sha512(mot_de_passe).digest()
hash_hex = hashlib.sha512(mot_de_passe).hexdigest()

print("Hachage SHA512")
print("Hash (hexadécimal) :", hash_hex)

# Vérifier le sens unique / déterminisme
hash_bytes_2 = hashlib.sha512(mot_de_passe).digest()
print("Même résultat:", hash_bytes == hash_bytes_2)

# ---------- 2. Encodage Base64 ----------
print("Encodage Base64 du hash")
message_encode = base64.b64encode(hash_bytes)
print("Hash encodé en Base64 :", message_encode)

message_decode = base64.b64decode(message_encode)
print("Décodage Base64 :", message_decode == hash_bytes)
