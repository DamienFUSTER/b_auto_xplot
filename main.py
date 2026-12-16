# --- PACKAGE IMPORTATION ---
# - Les packages -
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# Inspired from https://www.geeksforgeeks.org/python/command-line-arguments-in-python/
import sys

# - Options des packages -
pd.set_option("display.max_columns", 99999)
pd.set_option("display.max_rows", 99999)
pd.set_option("display.float_format", "{:.15f}".format)
import scienceplots
plt.style.use('science')
color = (0.85, 0.85, 0.85, 1)
single_color="#A6A6A6"



# --- FUNCTION ---
def data_importation(file) -> pd.DataFrame:
    """ Importation of data, we have to define which file can be used """
    # Peut être demander si c'est un excel ou csv 
    df = pd.read_csv(f"./data/{file}")
    return df

def boxplot_creation(df) -> None:
    """ Creation of the boxplot """
    # Je crée le boxplot
    plt.figure(figsize=(10,10))
    sns.boxplot(data=df, x="conditions", y="values", color=single_color)
    plt.xlabel("")
    plt.savefig("./figures/boxplot_test.png")
    plt.show()
    pass

# --- MAIN FUNCTION ---
def main():
    # Je récupère les arguments
    list_file = []
    for i in range(len(sys.argv)):
        # Le 0 c'est le nom du script 
        if i != 0:
            # Je prend le premier argument et je demande si c'est lui
            file = sys.argv[i]
            print(f"If your data is in {file} type {i}")
            list_file.append(file)
    numero_fichier = int(input("Quel numéro de fichier ? -> "))
    file = str(list_file[numero_fichier])

    df = data_importation(file)
    boxplot_creation(df)

    

# --- MAIN CODE ---
if __name__ == "__main__":
    main()
