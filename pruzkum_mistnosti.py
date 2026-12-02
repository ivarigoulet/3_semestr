import time
from collections import defaultdict, deque
from dataclasses import dataclass  #nacte dekorator


@dataclass          #konstruktor
class Hrana:
    """Struktura pro hranu grafu (cílový vrchol a váha)."""
    cil: int
    vaha: int = 1

def zmer_cas(funkce):
    def obal(*args, **kwargs):
        start=time.time()
        vysledek=funkce(*args, **kwargs)
        konec=time.time()
        print(f"Funkce bezela {konec-start:.6f} s.")
        return vysledek

    return obal


class Graf:
    """Třída reprezentující graf pomocí seznamu sousednosti."""

    def __init__(self) -> None:     #automaticky se zavola pri graf=Graf()
        self._seznam_sousedu: dict[int, list[Hrana]] = defaultdict(list)        #slovnik grafu, klicem je cislo vrcholu, hodnota je seznam hran ktere z nej vedou

    def pridej_hranu(self, od: int, do_vrcholu: int, vaha: int = 1) -> None:
        """Přidá orientovanou hranu (pro neorientovaný graf přidejte i obráceně)."""
        self._seznam_sousedu[od].append(Hrana(do_vrcholu, vaha))
        # Pokud by graf nebyl orientovaný, odkomentujte řádek níže:
        # self._seznam_sousedu[do_vrcholu].append(Hrana(od, vaha))

    @zmer_cas
    def dfs(self, start: int) -> None:
        """Prohledávání grafu do hloubky (Depth-First Search, rekurzivně)."""
        print(f"--- DFS (Start: {start}) ---")
        navstiveno: set[int] = set()        #vytvori prazdnou mnozinu
        self._dfs_rekurze(start, navstiveno)    #spusti pruchod ze startu a preda pomocne metode mnozinu
        print()

    def _dfs_rekurze(self, vrchol: int, navstiveno: set[int]) -> None:      
        """pomocna metoda, vnitrni pouzity"""
        navstiveno.add(vrchol)      #prida zpracovany vrchol
        print(vrchol, end=" ")

        for hrana in self._seznam_sousedu[vrchol]:      #pokracuje do vrcholu
            if hrana.cil not in navstiveno:
                self._dfs_rekurze(hrana.cil, navstiveno)    #metoda zavola sama sebe pro souseda

def nacti_pruchody(nazev_souboru):
    with open(nazev_souboru, "r", encoding="utf8") as soubor:
        for radek in soubor:
            od, kam=radek.split()
            yield int(od), int (kam)


if __name__ == "__main__":

    g=Graf()

    for od, kam in nacti_pruchody("mistnosti.txt"):
        g.pridej_hranu(od, kam)

    g.dfs(0)