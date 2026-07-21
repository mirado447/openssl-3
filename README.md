# TP OpenSSL — Hachage SHA-512 et encodage Base64

## Objectif

Ce TP couvre deux notions différentes :
- Le **hachage** (SHA-512) — une fonction à sens unique, irréversible, utilisée pour stocker des mots de passe de façon sécurisée
- L'**encodage Base64** — une simple transformation réversible, utilisée pour représenter des données binaires sous forme de texte.

## 1. Hachage simple avec SHA-512

```bash
echo -n "password" | openssl dgst -sha512
```

- `echo -n` : affiche le mot de passe **sans retour à la ligne**
- `openssl dgst -sha512` : calcule l'empreinte SHA-512 du texte reçu

## Effet d'avalanche — test de sensibilité du hachage

Pour illustrer une propriété fondamentale des fonctions de hachage cryptographiques, un test d'**effet d'avalanche** a été réalisé : un changement **minime** dans l'entrée (ex: une seule lettre modifiée) doit produire une empreinte **radicalement différente** en sortie — sans aucune corrélation visible avec le hash original.

### Test réalisé

```bash
echo -n "password" | openssl dgst -sha512
echo -n "password " | openssl dgst -sha512
```
*(ajout d'éspace à la fin : " ")*

## 2. Hachage sécurisé avec sel — `openssl passwd -6`

```bash
openssl passwd -6 "passwd"
```

- `-6` : indique l'algorithme **SHA-512 avec sel**, au format utilisé dans `/etc/shadow` sous Linux
- Un **sel aléatoire** est généré automatiquement à chaque exécution

## Demo Hachage SHA-512
[![asciicast](https://asciinema.org/a/jTF428JpNUKECXJJ.svg)](https://asciinema.org/a/jTF428JpNUKECXJJ)

## 3. Encodage Base64 (script Python)
[![asciicast](https://asciinema.org/a/f0RsDxlbfAUaD8LX.svg)](https://asciinema.org/a/f0RsDxlbfAUaD8LX)

