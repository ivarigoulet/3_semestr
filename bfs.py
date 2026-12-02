from collections import defaultdict, deque
from dataclasses import dataclass  #nacte dekorator



@dataclass          #konstruktor
class Hrana:
    """Struktura pro hranu grafu (cílový vrchol a váha)."""
    cil: int
    vaha: int = 1


class Graf:
    """Třída reprezentující graf pomocí seznamu sousednosti."""

    def __init__(self) -> None:     #automaticky se zavola pri graf=Graf()
        self._seznam_sousedu: dict[int, list[Hrana]] = defaultdict(list)          #slovnik grafu, klicem je cislo vrcholu, hodnota je seznam hran ktere z nej vedou

    def pridej_hranu(self, od: int, do_vrcholu: int, vaha: int = 1) -> None:
        """Přidá orientovanou hranu (pro neorientovaný graf přidejte i obráceně)."""
        self._seznam_sousedu[od].append(Hrana(do_vrcholu, vaha))
        # Pokud by graf nebyl orientovaný, odkomentujte řádek níže:
        # self._seznam_sousedu[do_vrcholu].append(Hrana(od, vaha))

    def bfs(self, start: int) -> None:
        """Prohledávání grafu do šířky (Breadth-First Search)."""
        print(f"--- BFS (Start: {start}) ---")

        navstiveno: set[int] = {start}      #vytvori mnozinu a ulozi start
        fronta: deque[int] = deque([start])     #vytvori frontu, na zacatku jen start

        while fronta:
            aktualni = fronta.popleft()     #vyjme prvni vrchol zleva a ulozi do aktualni
            print(aktualni, end=" ")        

            for hrana in self._seznam_sousedu[aktualni]:    #pruchod vsech hran vedoucich z aktualni vrchol
                if hrana.cil not in navstiveno:             #kontrola jestli jsme uz cilovy vrchol nenevstivili
                    navstiveno.add(hrana.cil)               #hrana.cil do navstiveno
                    fronta.append(hrana.cil)                #zaradime ho na konec fronty
        print()


if __name__ == "__main__":
    g = Graf()

    g.pridej_hranu(0,2)
    g.pridej_hranu(0,1)
    g.pridej_hranu(2,4)
    g.pridej_hranu(2,3)
    g.pridej_hranu(1,3)
    g.pridej_hranu(1,5)
    g.pridej_hranu(4,6)
    g.pridej_hranu(3,6)
    g.pridej_hranu(5,0)

    g.bfs(0)
