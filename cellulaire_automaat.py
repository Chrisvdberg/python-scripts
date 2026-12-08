"""Elementaire cellulaire automaat (Wolfram-regels 0-255).

Wat is het?
    Een rij cellen die elk "dood" (0) of "levend" (1) zijn. Elke stap maken we
    een nieuwe rij. De nieuwe waarde van een cel hangt alleen af van drie cellen
    uit de vorige rij: de linkerbuur, de cel zelf en de rechterbuur.

    Drie cellen van elk 0 of 1 geven 2^3 = 8 mogelijke patronen:

        patroon:   111  110  101  100  011  010  001  000
        Rule 30:    0    0    0    1    1    1    1    0

    De onderste rij bits, gelezen als binair getal (00011110), is precies 30.
    Daarom heet het "Rule 30". Elk getal van 0 t/m 255 is zo een andere regel.

Gebruik:  python3 cellulaire_automaat.py [regel] [generaties]
Voorbeeld: python3 cellulaire_automaat.py 30 40
"""
import sys


def volgende(rij, regel):
    """Bereken de volgende generatie uit de huidige rij.

    rij   -- lijst met 0'en en 1'en (de huidige generatie)
    regel -- getal 0..255 dat de regel beschrijft (bijv. 30)
    """
    n = len(rij)
    nieuw = []

    for i in range(n):
        # Haal de drie relevante cellen op. Met "% n" (modulo) laten we de rij
        # rondlopen: de linkerbuur van de eerste cel is de laatste cel, en de
        # rechterbuur van de laatste cel is de eerste. Zo hoeven we geen
        # aparte gevallen voor de randen te maken.
        links = rij[(i - 1) % n]
        midden = rij[i]
        rechts = rij[(i + 1) % n]

        # Maak van de drie bits één getal van 0 t/m 7.
        #   "<<" schuift bits naar links: links << 2 betekent links * 4,
        #   midden << 1 betekent midden * 2. Met "|" (bitwise OR) plakken we ze
        #   aan elkaar. Voorbeeld: links=1, midden=0, rechts=1 -> 101 binair = 5.
        index = (links << 2) | (midden << 1) | rechts

        # Zoek in het regelnummer op wat de nieuwe waarde moet zijn.
        #   "regel >> index" schuift het gewenste bit helemaal naar rechts,
        #   "& 1" houdt alleen dat laatste bit over (0 of 1).
        #   Voorbeeld Rule 30 (00011110), index 5: 00011110 >> 5 = 000 -> 0.
        #                                 index 2: 00011110 >> 2 = 000111 -> 1.
        nieuw.append((regel >> index) & 1)

    return nieuw


def main():
    # Lees de regel en het aantal generaties uit de command line.
    # sys.argv[0] is de scriptnaam zelf, dus argumenten beginnen bij [1].
    # Geef je niets mee, dan gebruiken we Rule 30 met 32 generaties.
    regel = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    generaties = int(sys.argv[2]) if len(sys.argv) > 2 else 32

    # Het patroon groeit per generatie maximaal 1 cel naar links en 1 naar
    # rechts. Met deze breedte past het precies, zonder de rand te raken.
    breedte = generaties * 2 + 1

    # Startsituatie: alles dood, behalve één levende cel in het midden.
    rij = [0] * breedte
    rij[breedte // 2] = 1

    # Hoofdlus: print de huidige rij en bereken dan de volgende.
    # Dit is de "recurrente formule": rij(t+1) = volgende(rij(t)).
    for _ in range(generaties):
        print("".join("█" if c else " " for c in rij))
        rij = volgende(rij, regel)


# Dit blok draait alleen als je het bestand direct uitvoert,
# niet als je het importeert vanuit een ander script.
if __name__ == "__main__":
    main()
