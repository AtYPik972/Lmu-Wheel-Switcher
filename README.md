# LMU Wheel Switcher

Un utilitaire gratuit pour **Le Mans Ultimate** qui permet de changer de volant (Fanatec GT3, LMP hybride, etc.) en un clic, sans éditer de fichier à la main.

![Icône](icone.png)

## Fonctionnalités

- Changement rapide entre plusieurs profils de volant (GT3, LMP hybride…)
- Gestion des fichiers JSON DirectInput du jeu
- Lancement de Le Mans Ultimate via Steam (facultatif)
- Interface disponible en 10 langues : anglais, français, allemand, espagnol, italien, néerlandais, portugais (Brésil), polonais, japonais et chinois simplifié
- Thème clair ou sombre au choix

## Installation

### Option 1 : installateur (recommandé)
1. Télécharge `LMU_Wheel_Switcher_Setup.exe` depuis la page [Releases](../../releases).
2. Lance-le et suis les instructions.
3. Un raccourci est créé sur le Bureau et dans le menu Démarrer.

### Option 2 : exécutable portable
1. Télécharge `LMU_Wheel_Switcher.exe` depuis la page [Releases](../../releases).
2. Place-le où tu veux et lance-le directement.

### Option 3 : depuis le code source
```bash
git clone https://github.com/TON_PSEUDO/lmu-wheel-switcher.git
cd lmu-wheel-switcher
pip install pyinstaller
python lmu_wheel_switcher.pyw
