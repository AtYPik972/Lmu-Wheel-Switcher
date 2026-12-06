# LMU Wheel Switcher

A free utility for Le Mans Ultimate that lets you switch between wheels (GT3, hybrid LMP, etc.) in a few clicks, without editing any files by hand.

Un utilitaire gratuit pour **Le Mans Ultimate** qui permet de changer de volant/roue (GT3, LMP hybride, etc.) en quelques clics, sans éditer de fichier à la main.

![Icône](icon.png)

![LMU Wheel Switcher screenshot](images/capture.png)

## Fonctionnalités

- Changement rapide entre plusieurs profils de volant (GT3, LMP hybride…)
- Gestion des fichiers JSON DirectInput du jeu
- Lancement de Le Mans Ultimate via Steam (facultatif)
- Interface disponible en 10 langues : anglais, français, allemand, espagnol, italien, néerlandais, portugais (Brésil), polonais, japonais et chinois simplifié
- Thème clair ou sombre au choix

## Installation

### Option 1 : installateur (recommandé)

1. Télécharge `LMU_Wheel_Switcher_Setup.exe` depuis la page [Releases](https://github.com/AtYPik972/Lmu-Wheel-Switcher/releases).
2. Lance-le et suis les instructions.
3. Un raccourci est créé sur le Bureau et dans le menu Démarrer.

### Option 2 : exécutable portable

1. Télécharge `LMU_Wheel_Switcher.exe` depuis la page [Releases](https://github.com/AtYPik972/Lmu-Wheel-Switcher/releases).
2. Place-le où tu veux et lance-le directement.

### Option 3 : depuis le code source

```bash
git clone https://github.com/AtYPik972/Lmu-Wheel-Switcher.git
cd Lmu-Wheel-Switcher
pip install pyinstaller
python lmu_wheel_switcher.pyw
```

## Configuration

Au premier lancement, indique le **dossier d'installation du jeu** via le bouton « Dossier du jeu ». Par défaut, il ressemble à :

```
<disque>:\SteamLibrary\steamapps\common\Le Mans Ultimate
```

(adapte le chemin à ton installation Steam ; tu peux le retrouver dans Steam : clic droit sur le jeu → Gérer → Parcourir les fichiers locaux.)

### Où sont les fichiers ?

Les données sont réparties à deux endroits, c'est normal :

| Élément | Emplacement |
|---|---|
| **Programme** (fichiers de l'application) | `%LOCALAPPDATA%\LMU Wheel Switcher\` |
| **Configuration** (`config.json`) | `%APPDATA%\LMUWheelSwitcher\` |
| **Profils de volant** (GT3, LMP…) | `%APPDATA%\LMUWheelSwitcher\profiles\` |
| **Sauvegardes** | `%APPDATA%\LMUWheelSwitcher\backups\` |
| **Réglage volant actif écrit par le jeu** | `<dossier du jeu>\UserData\player\direct input.json` |

Pour ouvrir rapidement ces dossiers, tape `%APPDATA%` ou `%LOCALAPPDATA%` dans la barre d'adresse de l'Explorateur.

### Ajouter un profil

1. Règle ton volant dans Le Mans Ultimate.
2. Dans l'application, clique sur **« Sauvegarder mes réglages »** et donne un nom au profil (ex. « GT Néo »).
3. Le profil apparaît dans `profiles\` et dans la liste de l'application.

### Changer de volant

1. Sélectionne le profil voulu dans la liste.
2. Clique sur **Appliquer** (avec ou sans lancement du jeu).

L'application remplace le fichier `direct input.json` du dossier `UserData\player`, c'est celui que lit le jeu.

## Licence

Ce projet est distribué sous licence [MIT](LICENSE). Copyright (c) 2026 AtYPik.
