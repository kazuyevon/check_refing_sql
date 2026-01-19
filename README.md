# Vérification Référence SQL (Configuration Produits)

Ce répertoire contient des outils pour la gestion des configurations de produits destinées à être envoyées dans une base de données MariaDB.

## Description

Le script principal, `check_refing.py`, permet de rechercher une référence de configuration spécifique (le "refing") parmi un ensemble de fichiers SQL générés.

L'objectif est d'identifier rapidement le fichier SQL qui contient la définition d'un produit particulier pour vérifier ou déboguer la génération des configurations avant leur insertion en base.

## Fonctionnement

1. Le script définit une référence cible (`refing_to_search`).
2. Il parcourt tous les fichiers `.sql` présents dans le même dossier que le script.
3. Si la référence est trouvée dans un fichier, le nom du fichier est affiché dans la console.
4. Le script tente ensuite d'ouvrir ce fichier automatiquement avec **Notepad++**.

## Prérequis

- Python 3.x
- Les fichiers `.sql` doivent être dans le même répertoire que le script.
- **Environnement** : Le script est configuré pour ouvrir Notepad++ sur Windows (`C:\Program Files (x86)\Notepad++\notepad++.exe`).
    - *Si vous êtes sur Linux ou macOS, ou si Notepad++ est installé ailleurs, vous devrez modifier la ligne `os.system(...)` dans le script.*

## Utilisation

Modifier la variable `refing_to_search` dans `check_refing.py` pour correspondre à la référence que vous cherchez, puis lancer le script :

```bash
python check_refing.py
```
