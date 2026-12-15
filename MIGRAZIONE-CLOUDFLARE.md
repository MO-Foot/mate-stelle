# Chiudere Mate Stelle con Cloudflare (guida passo passo)

Obiettivo: l'app non è più visibile a tutti. Si apre solo con un codice che arriva via email
agli indirizzi scelti da Mo. Così si possono mettere anche foto personali (uso privato).

Tempo: circa 20-30 minuti. Tutto gratis (GitHub Free + Cloudflare Free, Access gratuito fino a 50 persone).

Risultato: la nuova app sarà su **https://mate-stelle.pages.dev** (il nome esatto lo assegna Cloudflare).

---

## 0. Prima di tutto: salvare i progressi delle bambine ⚠️

Il nuovo indirizzo è un sito diverso, quindi i progressi salvati sul telefono e sul tablet **non passano da soli**.
Su **ogni dispositivo** (telefono di Minea, tablet di Gloria), ancora sul vecchio indirizzo:

1. Apri https://mo-foot.github.io/mate-stelle/ → **Area genitori**.
2. In "Copia di sicurezza" premi **Copia codice** e salvalo (per esempio mandalo a te stesso su WhatsApp o in una nota).

Fallo **prima** del passo 1: quando il repository diventa privato, il vecchio indirizzo smette di funzionare.

## 1. Rendere privato il repository su GitHub

1. Apri https://github.com/MO-Foot/mate-stelle/settings
2. In fondo, sezione **Danger Zone** → **Change repository visibility** → **Make private** → conferma.
3. GitHub Pages si spegne da solo (con il piano gratuito Pages non funziona sui repository privati).

## 2. Pubblicare l'app su Cloudflare Pages

1. Crea un account gratuito su https://dash.cloudflare.com/sign-up (se non ce l'hai).
2. Nel menu a sinistra: **Workers & Pages** → **Create** → scheda **Pages** → **Connect to Git** (o "Import an existing Git repository").
3. Collega GitHub e, quando chiede a quali repository dare accesso, scegli **solo `mate-stelle`**.
4. Impostazioni di build:
   - Project name: `mate-stelle`
   - Production branch: `main`
   - Framework preset: **None**
   - Build command: **lasciare vuoto**
   - Build output directory: **lasciare vuoto** (o `/`)
5. **Save and Deploy**. Dopo un minuto l'app è su `https://mate-stelle.pages.dev`.

Da qui in poi ogni modifica che faccio su GitHub viene pubblicata da sola su Cloudflare.

## 3. Chiudere l'accesso con Cloudflare Access (codice via email)

1. Dal pannello Cloudflare apri **Zero Trust** (menu a sinistra). La prima volta chiede un nome per il "team" e di scegliere il piano **Free** (può chiedere una carta, ma il piano Free non costa nulla).
2. **Access** → **Applications** → **Add an application** → **Self-hosted**.
3. Application name: `Mate Stelle`. Session duration: **1 month** (così le bambine non devono rifare l'accesso ogni giorno).
4. Application domain / destination: `mate-stelle.pages.dev` (senza percorso).
   Aggiungi anche una seconda riga `*.mate-stelle.pages.dev` per chiudere le versioni di prova.
5. Policy: nome `Famiglia`, Action **Allow**, Include → **Emails** → scrivi gli indirizzi email autorizzati
   (il tuo e quelli di chi apre l'app sui dispositivi delle bambine).
6. Login methods: lascia **One-time PIN** (codice via email). Salva.

Prova: apri `https://mate-stelle.pages.dev` in una finestra anonima. Deve chiedere l'email e mandare un codice.

## 4. Sui dispositivi delle bambine

1. Apri `https://mate-stelle.pages.dev`, inserisci un'email autorizzata e il codice ricevuto.
2. **Area genitori** → "Copia di sicurezza" → incolla il codice salvato al passo 0 → **Carica codice**.
3. Togli dalla schermata Home la vecchia icona e aggiungi quella nuova ("Aggiungi a schermata Home").

## 5. Foto personali

Dopo i passi 1-3 le foto si possono mettere nella cartella `foto-personali/` del repository
(istruzioni in `foto-personali/LEGGIMI.md`). Basta mandarle a Claude nel progetto: le aggiunge lui.

In alternativa, già adesso e su qualsiasi indirizzo, l'**Area genitori → Figurine personali** permette di caricare foto
che restano **solo su quel dispositivo** (non vanno online).
