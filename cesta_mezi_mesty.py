import time
from collections import defaultdict, deque
from dataclasses import dataclass  #nacte dekorator
import heapq     #pro dijkstra, vybere vzdy polozku s nejmensi vzd.
import math      #nekonecno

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

    def __init__(self) -> None:     
        """automaticky se zavola pri graf=Graf()"""
        self._seznam_sousedu: dict[int, list[Hrana]] = defaultdict(list)          #slovnik grafu, klicem je cislo vrcholu, hodnota je seznam hran ktere z nej vedou

    def pridej_hranu(self, od: int, do_vrcholu: int, vaha: int = 1) -> None:
        """Přidá orientovanou hranu (pro neorientovaný graf přidejte i obráceně)."""
        self._seznam_sousedu[od].append(Hrana(do_vrcholu, vaha))
        # Pokud by graf nebyl orientovaný, odkomentujte řádek níže:
        # self._seznam_sousedu[do_vrcholu].append(Hrana(od, vaha))

    @zmer_cas
    def dijkstra(self, start: int, cil: int) -> None:
        """Dijkstrův algoritmus pro nalezení nejkratší cesty v ohodnoceném grafu."""
        print(f"--- Dijkstra (Z {start} do {cil}) ---")

        vzdalenosti: dict[int, float] = {vrchol: math.inf for vrchol in self._seznam_sousedu}       #nastavi nekonecno vsem vrcholum ktere uz jsou klici v seznamu sousedu
        for hrany in self._seznam_sousedu.values():     #prochazi hodnoty slovniku, tedy jednotlive seznamy hran
            for hrana in hrany:
                vzdalenosti.setdefault(hrana.cil, math.inf) #jestli vrchol ve slovniku vzdalenosti jeste chybi, prida ho s nekonecnem
        vzdalenosti[start] = 0      #cesta ze startu do sebe stoji 0

        predchudci: dict[int, int] = {}
        # Prioritní fronta ukládá dvojice (vzdalenost, vrchol)
        pq: list[tuple[float, int]] = [(0, start)]      #prioritni frontas jednicou dvojici (vzd., fronta)

        while pq:
            aktualni_vzdalenost, aktualni_vrchol = heapq.heappop(pq)        #vyjme dvojici s nejmensi vzd. a rozdeli do dvou promennych= vzd. a vrchol

            # Optimalizace: delší cestu k již uzavřenému vrcholu ignorujeme
            if aktualni_vzdalenost > vzdalenosti[aktualni_vrchol]:
                continue

            if aktualni_vrchol == cil:
                break

            for hrana in self._seznam_sousedu[aktualni_vrchol]:
                nova_vzdalenost = aktualni_vzdalenost + hrana.vaha
                if nova_vzdalenost < vzdalenosti[hrana.cil]:
                    vzdalenosti[hrana.cil] = nova_vzdalenost        #ulozi lepsi vzd. k sousedovi
                    predchudci[hrana.cil] = aktualni_vrchol         #zapamatuje si pres ktery vrchol jsme se s sousedovi dostali
                    heapq.heappush(pq, (nova_vzdalenost, hrana.cil))        #vlozi souseda s lepsi vzd. do prioritni fronty, aby se pozdeji prozkoumali i jeho odchozi hrany

        if vzdalenosti.get(cil, math.inf) == math.inf:
            print("Cesta neexistuje.")
        else:
            print(f"Nejkratší vzdálenost: {int(vzdalenosti[cil])}")

            cesta: list[int] = []
            aktualni: int | None = cil
            while aktualni is not None:
                cesta.append(aktualni)
                if aktualni == start:
                    break
                aktualni = predchudci.get(aktualni)
            cesta.reverse()

            print("Cesta:", " -> ".join(map(str, cesta)))


def nacti_silnice(nazev_souboru):
    with open(nazev_souboru, "r", encoding="utf8") as soubor:
        for radek in soubor:
            od, kam, cena=radek.split()
            yield int(od), int(kam), int(cena)



if __name__ == "__main__":

    g=Graf()

    for od, kam, cena in nacti_silnice("silnice.txt"):
        g.pridej_hranu(od, kam, cena)

    g.dijkstra(0,5)
   