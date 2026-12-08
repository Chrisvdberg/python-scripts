# Neurale netwerken

Mijn uitwerkingen bij de YouTube-serie **Neural Networks: Zero to Hero** van Andrej Karpathy.

| Bestand | Video | Wat gebeurt er? |
|---|---|---|
| [`micrograd.py`](micrograd.py) | [The spelled-out intro to neural networks and backpropagation: building micrograd](https://www.youtube.com/watch?v=VMj-3S1tku0) | Een eigen `Value`-klasse die bijhoudt hoe getallen uit elkaar ontstaan (`+`, `*`, `tanh`). Daarmee kun je via de kettingregel de afgeleiden (gradiënten) terugrekenen: backpropagation. Het script tekent de rekengraaf van één neuron. |
| [`gpt_bigram.py`](gpt_bigram.py) | [Let's build GPT: from scratch, in code, spelled out](https://www.youtube.com/watch?v=kCc8FmEb1nY) | Een bigram-taalmodel in PyTorch dat getraind wordt op Shakespeare en daarna zelf (onzin-)tekst in Shakespeare-stijl genereert. |
| [`input.txt`](input.txt) | | *Tiny Shakespeare*: de trainingstekst voor `gpt_bigram.py` (ongeveer 1 MB). |
| [`graph.svg`](graph.svg) | | Voorbeelduitvoer van `micrograd.py`. |

![Rekengraaf van één neuron](graph.svg)

## Benodigdheden

```
pip install -r requirements.txt
brew install graphviz        # nodig om de graaf te tekenen (macOS)
```

## Uitvoeren

Voer de scripts uit vanuit deze map, zodat `input.txt` gevonden wordt:

```
cd neurale-netwerken
python micrograd.py      # opent graph.svg met de rekengraaf
python gpt_bigram.py     # traint het model en print gegenereerde tekst
```
