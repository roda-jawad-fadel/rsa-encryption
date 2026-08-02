# RSA

C'était mon projet tutoré de L3 (maths, Paris 8), sur la théorie de
l'information. Rapport complet dans `rapport_RSA.pdf` si vous voulez le
détail des démonstrations, ici c'est juste le code.

La question de départ du projet c'était : pourquoi RSA repose autant sur les
nombres premiers ? Réponse courte : parce que multiplier deux grands nombres
premiers est trivial pour un ordinateur, mais retrouver ces deux nombres à
partir du résultat (la factorisation) prend un temps déraisonnable si les
nombres sont assez grands. Toute la sécurité de RSA vient de cet écart.

Concrètement le script fait :
- génère deux nombres premiers p et q
- calcule n = p*q et phi(n) = (p-1)(q-1)
- en déduit une clé publique (n, e) et une clé privée (n, d)
- chiffre/déchiffre avec ces clés

```
pip install sympy
python3 rsa.py
```

Ça chiffre puis déchiffre le mot "CHAT", même exemple que dans le rapport,
pour vérifier que tout tourne correctement.

Bien sûr les clés ici font 16 bits, donc c'est cassable en une seconde —
aucun rapport avec du RSA réel (2048/4096 bits). C'est juste pour voir le
mécanisme en entier sans attendre 10 minutes de calcul.
