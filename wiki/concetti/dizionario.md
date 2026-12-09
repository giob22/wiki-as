---
tipo: concetto
importanza_esame: alta
prerequisiti: [tipo-di-dato-astratto]
fonti_pdf: ["18 - Dizionari.pdf#page=3", "18 - Dizionari.pdf#page=6", "18 - Dizionari.pdf#page=7"]
---

# Dizionario

## Definizione · [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=5|p. 5]], [[18 - Dizionari.pdf#page=6|p. 6]]

Per ogni chiave presente $k$ esiste esattamente un record $x$ dell'insieme $S$ tale che $key[x]=k$. Il dizionario è il tipo di dato astratto che espone le operazioni su questi record.

## Spiegazione · [[18 - Dizionari.pdf#page=2|p. 2]], [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=4|p. 4]], [[18 - Dizionari.pdf#page=5|p. 5]]

Un array permette di accedere a una cella conoscendo la base e l'offset. L'indice può essere indipendente dal significato del contenuto. Nell'archivio delle età, le celle 0, 1, 2 contengono rispettivamente 27, 22, 28. `ARRAY[1]` restituisce 22.

Un dizionario associa a ciascuna chiave presente un elemento o un valore. Le chiavi sono distinte e consentono di cercare il record senza conoscerne la posizione.

| Matricola | Nome |
|---|---|
| 1042 | Anna |
| 2317 | Luca |
| 5080 | Sara |

`SEARCH(2317)` trova il record di Luca.

La figura usa le parentesi graffe per delimitare il dizionario, i due punti tra chiave e valore e le virgole tra coppie. Esempio: `{"Dexter":"Chicken", "Sarah":"Cheese", "Li":"Burgers"}`. Il secondo schema associa NAME a PARAS, AGE a 27, COUNTRY a INDIA e CITY a DELHI. Il riquadro esterno è l'insieme $S$, un record è un elemento $s$, $k$ è la chiave cercata e $x$ il riferimento al record trovato.

## Operazioni sugli insiemi dinamici · [[18 - Dizionari.pdf#page=6|p. 6]], [[18 - Dizionari.pdf#page=7|p. 7]]

| Operazione | Risultato o effetto |
|---|---|
| `SEARCH(S, k)` | Restituisce un riferimento $x$ con $key[x]=k$, o NIL se la chiave manca. |
| `INSERT(S, x)` | Aggiunge l'elemento $x$ a $S$. |
| `DELETE(S, x)` | Rimuove l'elemento dato il suo riferimento $x$. |
| `MIN(S)`, `MAX(S)` | In un insieme non vuoto di chiavi totalmente ordinate, restituiscono l'elemento di chiave minima o massima. |
| `PREDECESSOR(S, x)` | Restituisce l'elemento con la maggiore chiave strettamente minore di $key[x]$, o NIL se $x$ è il minimo. |
| `SUCCESSOR(S, x)` | Restituisce l'elemento con la minore chiave strettamente maggiore di $key[x]$, o NIL se $x$ è il massimo. |

La rappresentazione cambia i costi: una scelta favorevole a un'operazione può penalizzarne un'altra.

## Perché importa · [[18 - Dizionari.pdf#page=7|p. 7]], [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=13|p. 13]]

L'interfaccia consente di confrontare rappresentazioni diverse per lo stesso insieme di operazioni. [[dizionari-con-array-e-liste]] esplicita quali costi cambiano ordinando i record. [[tabella-a-indirizzamento-diretto]] mostra il caso in cui la chiave può essere usata come indice.

## Connessioni · [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=7|p. 7]]

- [[tipo-di-dato-astratto]] distingue contratto e rappresentazione.
- [[albero-binario-di-ricerca]] mantiene l'ordine delle chiavi tramite la struttura dell'albero.

## Fonti · [[18 - Dizionari.pdf#page=2|p. 2]], [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=4|p. 4]], [[18 - Dizionari.pdf#page=5|p. 5]], [[18 - Dizionari.pdf#page=6|p. 6]], [[18 - Dizionari.pdf#page=7|p. 7]]

- [[lezione-18-dizionari]]

<!-- nav:inizio -->
---
**Lezione 18 · pagina 2 di 5** · ← [[lezione-18-dizionari|Lezione 18: introduzione e riepilogo]] · [[lezioni|Indice]] · [[dizionari-con-array-e-liste|Dizionari con array e liste]] →
<!-- nav:fine -->
