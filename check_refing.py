import os

# La référence de configuration produit à rechercher dans les fichiers SQL.
# C'est cette chaîne qui sera cherchée pour identifier le bon fichier de configuration destiné à MariaDB.
refing_to_search = "TOMBOLA_TICKET-99X210-80G-OFF_WHITE-BLACKFRONT_WHITEFRONT-NO_NUMBER-1LINE-100_TICKETS_BACK"

def search_ref(refing):
    """
    Parcourt tous les fichiers .sql dans le répertoire courant pour trouver
    celui qui contient la référence spécifiée.
    
    Si trouvé, ouvre le fichier avec Notepad++.
    """
    # Obtient le chemin du répertoire où se trouve ce script
    directory = os.path.dirname(os.path.abspath(__file__))
    
    # Parcourt tous les fichiers du répertoire
    for filename in os.listdir(directory):
        # Ne traite que les fichiers avec l'extension .sql
        if filename.endswith('.sql'):
            # Ouvre le fichier en lecture
            with open(os.path.join(directory, filename), 'r') as file:
                lines = file.readlines()
                
                if lines:
                    for line in lines:
                        # Vérifie si la référence recherchée est présente dans la ligne
                        if refing in line:
                            print(f"Trouvé dans : {filename}")
                            # Ouvre le fichier trouvé avec Notepad++ (Chemin Windows spécifique)
                            # Note: Cette commande ne fonctionnera que sous un environnement Windows avec Notepad++ installé à cet emplacement.
                            os.system('"C:\\Program Files (x86)\\Notepad++\\notepad++.exe" ' + os.path.join(directory, filename))
                            break

# Lance la recherche avec la référence définie
search_ref(refing_to_search)