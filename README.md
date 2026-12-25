# Silicio, atlante dei processori

**Il sito: <https://gabriele2314.github.io/silicio/>**

Un sito in italiano per cercare un processore e capire subito com'è: core, anno di uscita, architettura, tipo d'uso, punteggio e sistema operativo consigliato. Il database ha 6.011 modelli dal 1971 al 2026, dall'Intel 4004 ai chip di quest'anno: PC, server, smartphone, console e schede embedded.

[![La pagina iniziale: un wafer di silicio in cui ogni quadratino è un processore, con la ricerca e la scheda del modello scelto](schermata.jpg)](https://gabriele2314.github.io/silicio/)

## Aprirlo sul proprio computer

La pagina carica il database da un file a parte, e i browser non lo permettono se si apre `index.html` con un doppio clic. Serve un piccolo server locale. Con Python basta scaricare questa cartella, aprire un terminale al suo interno e scrivere:

```bash
python3 -m http.server 8000
```

Il sito è poi all'indirizzo <http://localhost:8000>.

## Che cosa c'è nella cartella

| File | Contenuto |
|---|---|
| `index.html` | Il sito completo |
| `processori.json` | Il database |
| `sorgenti/` | I pezzi da cui nasce `index.html`: struttura, stile, testi, disegno dei chip, wafer in 3D |
| `strumenti/` | Gli script Python che costruiscono e controllano il database |

## Il punteggio

- **Potenza**, da 0 a 100: parte dai risultati medi di PassMark CPU Mark. Ogni 10 punti la potenza raddoppia, e il 100 è il più veloce misurato, l'AMD Ryzen Threadripper PRO 9995WX.
- **Efficienza**: la potenza divisa per i watt dichiarati dal produttore, sulla stessa scala.
- **Punteggio**: 70% potenza e 30% efficienza. Nella classifica il peso si può cambiare.

Per 1.161 modelli manca una misura affidabile: la potenza è stimata da core, frequenza e architettura, e porta il segno ≈. Anche alcune date e alcuni consumi sono indicativi, soprattutto per i chip ARM e storici. I disegni dei chip sono schemi ricavati dai dati, non foto.

## Il sistema operativo

La scheda propone prima il sistema dell'epoca, quello su cui il processore girava di solito: Windows XP, 7, 10, un Windows Server, Android. È ricavato da anno, formato e uso con la funzione `sistemi` in `sorgenti/testi.js`, quindi è indicativo. Sotto, quando è diverso, c'è il sistema per usarlo oggi, spesso una distribuzione Linux.

## Modificare il sito

Si cambiano i file in `sorgenti/`, poi si ricompone la pagina:

```bash
python3 -I strumenti/assembla.py
```

Per rifare il database servono i quattro file della cartella `dataset` di [cpu-spec-dataset](https://github.com/felixsteinke/cpu-spec-dataset): `amd-cpus.csv`, `ampere-cpus.csv`, `benchmark-cpus.csv` e `intel-cpus.csv`. Qui non sono inclusi. Una volta salvati in una cartella:

```bash
python3 -I strumenti/costruisci_database.py CARTELLA_DEI_CSV processori.json
python3 -I strumenti/verifica.py processori.json
```

## Fonti e licenza

I dati vengono da [cpu-spec-dataset](https://github.com/felixsteinke/cpu-spec-dataset), che raccoglie le schede di Intel, AMD e Ampere e i risultati di [PassMark](https://www.cpubenchmark.net/), e dagli [elenchi Microsoft](https://learn.microsoft.com/en-us/windows-hardware/design/minimum/windows-processor-requirements) dei processori supportati da Windows 11. Le schede dei chip storici, Apple e ARM sono compilate a mano. Dati raccolti a dicembre 2026.

Il progetto ha la stessa licenza del dataset da cui deriva, la [AGPL-3.0](LICENSE). I nomi dei prodotti sono marchi dei rispettivi proprietari.

I punteggi sono indici calcolati da questo progetto a partire dai risultati di PassMark CPU Mark. Non sono risultati ufficiali, e il progetto non è collegato a PassMark né ai produttori citati.
