# Mate Stelle ⭐ — tabelline per Minea e Gloria

App web (una sola pagina, nessun server) per allenare le tabelline di terza elementare
(programma ticinese): in particolare × 0, × 2, × 4, × 5 e : 2, ma si possono attivare tutte.

- Due accessi separati (Minea e Gloria), ognuno con un codice segreto di 3 disegni.
- Allenamento da 10 domande, sfida da 60 secondi, pagina per studiare le tabelline.
- Ogni 10 stelle una busta di figurine: Katseye, K-pop, Masha e Orso.
- Area genitori (con domanda di controllo): statistiche per tabellina, fatti da ripassare, copia di sicurezza.
- I progressi sono salvati sul dispositivo (localStorage). Funziona anche offline.

## Foto
Tutte le figurine vengono da [Wikimedia Commons](https://commons.wikimedia.org) con licenze libere
(CC BY, CC BY-SA, CC0, pubblico dominio). Autore e licenza sono indicati sotto ogni figurina
e nella pagina "Crediti delle foto" dell'app.

## Pubblicazione
GitHub Pages: Settings → Pages → Deploy from branch → `main` / root.
Quando si aggiorna `index.html`, cambiare il numero `CACHE` in `sw.js`.

## Chiudere il sito (Cloudflare)
Vedi [MIGRAZIONE-CLOUDFLARE.md](MIGRAZIONE-CLOUDFLARE.md). Foto personali: cartella `foto-personali/` (solo dopo la chiusura)
oppure Area genitori → Figurine personali (restano sul dispositivo).
