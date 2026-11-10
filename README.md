# 🎮 WiiUsb — Suite USB Loader & Homebrew Nintendo Wii / GameCube

> **Kit complet d'outils PC et d'applications Homebrew pour Nintendo Wii (et vWii sur Wii U)** permettant de dumper, convertir, organiser et exécuter des jeux Wii et GameCube depuis un disque dur ou une clé USB.

---

## 🎯 Vue d'ensemble du Kit

Ce répertoire réunit les applications consoles et utilitaires Windows incontournables pour le jeu sur support USB externe :

### 1. Applications Console (`apps/` - À placer sur la carte SD ou clé USB)
- **`usbloader_gx` (USB Loader GX)** : Le lanceur de sauvegardes Wii le plus complet (interface graphique avec jaquettes 3D, bannières animées, codes de triche Ocarina, contrôle parental).
- **`Nintendont`** : Moteur d'exécution GameCube natif pour Wii et vWii. Émule les cartes mémoires GameCube, force l'affichage 480p / 16:9, et supporte les manettes USB (PS3, PS4, Xbox).
- **`CleanRip`** : Outil de dump officiel pour copier directement vos disques optiques originaux Wii et GameCube sur support USB sans ordinateur.
- **`controllers/`** : Fichiers de configuration `.ini` pour utiliser des manettes modernes sur GameCube avec Nintendont.

### 2. Outils PC Windows (`Program Files/`)
- **`WiiBackupManager`** : Gestionnaire de bibliothèque de jeux Wii pour PC. Convertit les ISO bruts au format compacté `.wbfs`, découpe automatiquement les jeux de plus de 4 Go pour le système de fichiers FAT32, et télécharge automatiquement les jaquettes.
- **`FAT32_GUI_Formatter` (guiformat)** : Utilitaire indispensable pour formater les disques durs et clés USB de grande capacité (> 32 Go) en FAT32 avec des clusters de 32 Ko (impératif pour la Wii).
- **`NKit`** : Outil de compression sans perte et de restauration d'images disques GameCube et Wii.
- **`GCBM` (GameCube Backup Manager)** : Organisation et renommage standardisé des ISOs GameCube (`games/NomDuJeu [ID]/game.iso`).

---

## 🏗️ Structure du Répertoire

```
WiiUsb/
├── apps/                              # Dossier d'applications pour la Chaîne Homebrew
│   ├── CleanRip/                      # Dump de disques physiques
│   ├── Nintendont/                    # Lanceur GameCube
│   └── usbloader_gx/                  # Lanceur Wii
├── controllers/                       # Mappings de manettes pour Nintendont (DualShock, etc.)
├── Program Files/                     # Utilitaires Windows
│   ├── FAT32_GUI_Formatter/           # Formatage FAT32 grande capacité
│   ├── GCBM/                          # GameCube Backup Manager
│   ├── NKit/                          # Compresseur / décompresseur NKit
│   └── WiiBackupManager/              # Gestionnaire de disques et jaquettes WBFS
├── WBFS/                              # Dossier cible de stockage des backups Wii
└── README.md                          # Documentation technique
```

---

## 🚀 Guide de Préparation d'une Clé ou Disque USB

### Étape 1 : Formatage du support USB
1. Ouvrir `Program Files/FAT32_GUI_Formatter/guiformat.exe`.
2. Sélectionner la lettre de votre clé USB ou disque dur externe.
3. Choisir **Allocation unit size : 32768 (32 KB)**.
4. Lancer le formatage (le disque doit avoir une table de partitionnement **MBR**, les tables GPT ne sont pas reconnues par la Wii).

### Étape 2 : Copie des applications Homebrew
Copier le dossier `apps/` à la racine de votre carte SD ou clé USB :
```text
X:\apps\usbloader_gx\
X:\apps\Nintendont\
X:\apps\CleanRip\
```

### Étape 3 : Transfert des jeux avec Wii Backup Manager
1. Lancer `Program Files/WiiBackupManager/WiiBackupManager.exe`.
2. Aller dans l'onglet **Disque 1** > Sélectionner le lecteur USB.
3. Aller dans l'onglet **Fichiers** > Ajouter vos fichiers ISO.
4. Cocher les jeux voulus et cliquer sur **Transférer > Disque 1**.
5. Les jeux sont automatiquement convertis et placés dans `X:\wbfs\Titre [GameID]\GameID.wbfs`.

### Étape 4 : Connexion à la Wii
> ⚠️ **IMPORTANT : Port USB physique**  
> Sur la Nintendo Wii d'origine, le disque dur doit impérativement être branché sur le **Port USB 0** :
> - Si la console est posée à plat : le port du **bas**.
> - Si la console est posée verticalement : le port le plus proche du bord extérieur.

---

## 🔍 Validation & Tests Effectués

| Logiciel | Résultat | Notes |
|---|---|---|
| `WiiBackupManager.exe` | ✅ Validé | Version fonctionnelle avec support multi-langues |
| `guiformat.exe` | ✅ Validé | Utilitaire 32-bit/64-bit compatible Windows 10/11 |
| Fichiers `.dol` Homebrew | ✅ Présents | `boot.dol` présent pour CleanRip, Nintendont et USB Loader GX |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez assister un utilisateur sur ce projet :
1. **Dépannage Écran Noir au Lancement d'un Jeu** :
   - Vérifier l'installation des cIOS d2x sur la console :
     - Slot 249 : base 56 (v10-beta52 ou v10-beta53-alt)
     - Slot 250 : base 57
   - Dans les paramètres de jeu d'USB Loader GX, basculer le Game IOS sur 249 ou 250.
2. **Arborescence GameCube Requise par Nintendont** :
   - Chaque jeu GameCube doit impérativement respecter ce schéma de nommage sur la racine du disque :  
     `X:\games\Nom Du Jeu\game.iso` (et optionnellement `disc2.iso` pour les jeux multi-disques).
