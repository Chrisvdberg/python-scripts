# Python-scripts

Kleine Python-scripts om mee te spelen en van te leren.

| Script | Wat doet het? |
|---|---|
| [`cellulaire_automaat.py`](cellulaire_automaat.py) | Elementaire cellulaire automaat (Wolfram-regels 0–255). Eén rij cellen, elke nieuwe rij volgt uit de vorige. Rule 30 geeft chaos, Rule 90 de Sierpiński-driehoek. |
| [`neurale-netwerken/`](neurale-netwerken/) | Uitwerkingen bij *Neural Networks: Zero to Hero* van Andrej Karpathy: micrograd (backpropagation) en een eerste GPT-taalmodel. |

## Gebruik

De cellulaire automaat heeft alleen Python 3 nodig. Voor `neurale-netwerken/`, zie de README in die map.

```
python3 cellulaire_automaat.py            # Rule 30, 32 generaties
python3 cellulaire_automaat.py 90 32      # Sierpiński-driehoek
python3 cellulaire_automaat.py 110 60     # Rule 110
```

Een interactieve versie in de browser staat op [www.vdberg.eu/automaat](https://www.vdberg.eu/automaat/).
