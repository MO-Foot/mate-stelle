# Foto personali (solo con il sito chiuso!)

Questa cartella serve per le figurine con foto proprie (per esempio i personaggi di Masha e Orso).
**Mettere qui le foto solo dopo che il repository è privato e il sito è protetto da Cloudflare Access**
(vedi `MIGRAZIONE-CLOUDFLARE.md`), perché finché il sito è pubblico chiunque potrebbe vederle.

1. Copia le foto in questa cartella (jpg o png, meglio non più grandi di 1000 px).
2. Aggiungi una riga per ogni foto in `elenco.json`:

```json
[
  { "file": "pinguino.jpg", "nome": "Pinguino", "th": "masha" },
  { "file": "lupi.jpg", "nome": "I lupi", "th": "masha" }
]
```

`th` è la collezione: `masha` (Masha e Orso), `katseye`, `kpop` oppure `bosco` (Amici del bosco).
Le nuove figurine compaiono da sole nelle buste di entrambe le bambine.
