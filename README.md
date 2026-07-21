# TP OpenSSL — Hachage SHA-512 et encodage Base64

## Objectif

Ce TP couvre deux notions différentes mais souvent confondues :
- Le **hachage** (SHA-512) — une fonction à sens unique, irréversible, utilisée pour stocker des mots de passe de façon sécurisée
- L'**encodage Base64** — une simple transformation réversible, utilisée pour représenter des données binaires sous forme de texte (ce n'est **pas** du chiffrement ni du hachage)

## 1. Hachage simple avec SHA-512

```bash
echo -n "password" | openssl dgst -sha512
```

- `echo -n` : affiche le mot de passe **sans retour à la ligne** (important — un `\n` en trop changerait le résultat du hachage)
- `openssl dgst -sha512` : calcule l'empreinte SHA-512 du texte reçu

**Résultat** : une empreinte de 512 bits (128 caractères hexadécimaux), toujours la même pour un mot de passe donné.

⚠️ **Limite de cette méthode** : sans sel (salt), deux utilisateurs avec le même mot de passe auront exactement le même hash — vulnérable aux attaques par tables arc-en-ciel (*rainbow tables*).

## 2. Hachage sécurisé avec sel — `openssl passwd -6`

```bash
openssl passwd -6 "passwd"
```

- `-6` : indique l'algorithme **SHA-512 avec sel**, au format utilisé dans `/etc/shadow` sous Linux
- Un **sel aléatoire** est généré automatiquement à chaque exécution

## Demo Hachage SHA-512
[![asciicast](https://asciinema.org/a/IeglTCiuHiBCTfaM.svg)](https://asciinema.org/a/IeglTCiuHiBCTfaM)

## 3. Encodage Base64 (script Python)
[![asciicast](https://asciinema.org/a/f0RsDxlbfAUaD8LX.svg)](https://asciinema.org/a/f0RsDxlbfAUaD8LX)


