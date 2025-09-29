"""Module pour la lecture et le traitement de listes d'entiers depuis un fichier CSV."""

from csv import reader

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l = []

    with open(filename, 'r', encoding='utf-8') as f:
        r = reader(f, delimiter=';')
        for i in r:
            # Conversion de chaque valeur en int
            l.append([int(val) for val in i])
    return l

def get_list_k(data, k):
    """Retourne la k-ième liste de data."""
    return data[k]

def get_first(l):
    """Retourne le premier élément de la liste l."""
    return l[0]

def get_last(l):
    """Retourne le dernier élément de la liste l."""
    return l[-1]

def get_max(l):
    """Retourne le maximum de la liste l."""
    return max(l)

def get_min(l):
    """Retourne le minimum de la liste l."""
    return min(l)

def get_sum(l):
    """Retourne la somme des éléments de la liste l."""
    return sum(l)


#### Fonction principale


def main():
    """Fonction principale du programme."""
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(f"{i:02}", l)
    k = 37
    print(k, get_list_k(data, 37))


if __name__ == "__main__":
    main()
