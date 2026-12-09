---
tipo: fonte
titolo: "Implementazione dei dizionari"
file_raw: "18 - Dizionari.pdf"
pagine: "1-15"
data_ingest: 2026-12-09
formato: slide-pdf
argomenti: [dizionari, insiemi dinamici, array, liste concatenate, indirizzamento diretto]
---

# Lezione 18 — Implementazione dei dizionari (18 - Dizionari.pdf)

## Sommario · [[18 - Dizionari.pdf#page=1|p. 1]], [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=15|p. 15]]

Le slide del Prof. Stefano Marrone introducono il dizionario come tipo astratto e confrontano array, liste e tabelle a indirizzamento diretto. Il frontespizio richiama *Lecture 4: Elementary Data Structures* di Steven Skiena.

## Percorso della lezione

1. [[dizionario]] — pp. 2–7: associazione chiave-valore e operazioni sugli insiemi dinamici.
2. [[dizionari-con-array-e-liste]] — pp. 8–12: rappresentazioni e confronto dei costi.
3. [[tabella-a-indirizzamento-diretto]] — pp. 13–15: una cella per chiave possibile.
4. [[operazioni-a-indirizzamento-diretto]] — p. 14: pseudocodice e traccia delle tre operazioni.

*Già lette, riprese in questa lezione: [[array]], [[array-dinamico]], [[lista-concatenata]], [[ricerca-binaria]].*

## Punti chiave · [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=6|p. 6]], [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]], [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]], [[18 - Dizionari.pdf#page=15|p. 15]]

1. La chiave identifica il record. La rappresentazione determina come trovarlo.
2. I costi di DELETE e delle operazioni d'ordine dipendono anche dal fatto che la posizione o il nodo siano già noti.
3. L'indirizzamento diretto rende costanti le tre operazioni di base e riserva una cella per ogni chiave possibile.

## Concetti introdotti · [[18 - Dizionari.pdf#page=3|p. 3]], [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=13|p. 13]]

- [[dizionario]]
- [[dizionari-con-array-e-liste]]
- [[tabella-a-indirizzamento-diretto]]

## Domande aperte e refusi · [[18 - Dizionari.pdf#page=7|p. 7]], [[18 - Dizionari.pdf#page=15|p. 15]]

- ⚠️ La slide 7 scambia gli estremi per il risultato NIL. Il predecessore manca al minimo, il successore al massimo.
- Come conservare la ricerca rapida quando le chiavi possibili sono molte e quelle presenti sono poche? La slide 15 pone il problema per motivare le tabelle hash.

## Domande da esame · [[18 - Dizionari.pdf#page=6|p. 6]], [[18 - Dizionari.pdf#page=7|p. 7]], [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]], [[18 - Dizionari.pdf#page=14|p. 14]], [[18 - Dizionari.pdf#page=15|p. 15]]

1. Quali argomenti ricevono SEARCH e DELETE? Quale risultato dà SEARCH se la chiave manca?
2. Perché ordinare l'array migliora SEARCH e peggiora il costo massimo di INSERT e DELETE?
3. Quali ipotesi rendono costante DELETE in un array non ordinato e in una lista doppiamente concatenata?
4. Come cambia il costo di INSERT distinguendo slot libero, ridimensionamento e controllo dei duplicati?
5. Scrivi SEARCH, INSERT e DELETE per l'indirizzamento diretto. Quanto spazio serve con un milione di chiavi possibili e mille presenti?

<!-- nav:inizio -->
---
**Lezione 18 · pagina 1 di 5** · ← [[analisi-ammortizzata-degli-splay-tree|Analisi ammortizzata degli splay tree]] · [[lezioni|Indice]] · [[dizionario|Dizionario]] →
<!-- nav:fine -->
