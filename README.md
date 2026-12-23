# Maison Dhondt, catalogue sur QR code

Application web de la Maison Dhondt. Les cigares, les photos et l'agenda sont chiffrés (AES-GCM) dans `coffre/`.
Ils ne s'ouvrent qu'avec la clé contenue dans le QR code du magasin. La clé n'est pas dans ce dépôt.

- Mettre à jour : `python outils/coffre.py ouvrir CLE ../source`, modifier les fichiers, puis `fermer`.
- Changer le QR code : `fermer` avec une nouvelle clé. L'ancien QR code cesse de fonctionner.
