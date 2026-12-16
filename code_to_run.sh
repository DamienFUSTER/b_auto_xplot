#!/bin/bash

# J'annonce le lancement du script
echo "Script started"

# Je récupère la liste des fichiers dans data
list_data=$(ls ./data)

# Je lance le script python 
python3 main.py $list_data

# J'annonce la fin du script
echo "Script finished"
