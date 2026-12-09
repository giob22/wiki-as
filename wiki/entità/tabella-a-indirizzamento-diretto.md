---
tipo: entità
categoria: struttura-dati
fonti_pdf: ["18 - Dizionari.pdf#page=13", "18 - Dizionari.pdf#page=14", "18 - Dizionari.pdf#page=15"]
---

# Tabella a indirizzamento diretto

## Rappresentazione, invariante ed esempio · [[18 - Dizionari.pdf#page=13|p. 13]]

Per un piccolo universo di interi $U=\{0,1,\ldots,m-1\}$, una tabella $T$ di $m$ celle usa la chiave direttamente come indice. Per l'insieme $K\subseteq U$ delle chiavi presenti, $T[k]$ contiene un riferimento $x_k$ al record se $k\in K$, altrimenti NIL.

| Indice | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Contenuto | NIL | NIL | $x_2$ | $x_3$ | NIL | $x_5$ | NIL | NIL | $x_8$ | NIL |

Qui $K=\{2,3,5,8\}$. `SEARCH(5)` legge direttamente $T[5]=x_5$.

All'inizio tutte le celle sono NIL. Ogni aggiornamento ristabilisce la corrispondenza tra slot occupati e record presenti.

## Operazioni · [[18 - Dizionari.pdf#page=14|p. 14]]

[[operazioni-a-indirizzamento-diretto]] riporta il codice e verifica SEARCH, INSERT e DELETE. Ciascuna operazione costa $O(1)$ con chiavi valide e accesso diretto.

## Complessità · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]], [[18 - Dizionari.pdf#page=15|p. 15]]

🧩 La capacità è esattamente $m$ celle di riferimenti. Con $n=|K|$ record presenti sono occupate $n$ celle e ne rimangono $m-n$ vuote. Nell'esempio a dieci celle, $10-4=6$ celle sono vuote. Il costo in spazio della sola tabella è quindi $\Theta(m)$, con costanti unitarie contando le celle.

Se $m$ è molto grande, allocare la tabella può essere impraticabile. Con 1.000.000 di chiavi possibili e 1.000 presenti, ci sono 1.000 celle occupate e 999.000 celle vuote. La domanda che motiva le tabelle hash è come mantenere rapida la ricerca senza riservare una cella per ogni chiave possibile.

## Connessioni · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=15|p. 15]]

- [[dizionario]] espone le stesse operazioni con altre rappresentazioni.
- [[array]] fornisce l'accesso diretto per indice.

## Fonti · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]], [[18 - Dizionari.pdf#page=15|p. 15]]

- [[lezione-18-dizionari]]

<!-- nav:inizio -->
---
**Lezione 18 · pagina 4 di 5** · ← [[dizionari-con-array-e-liste|Dizionari con array e liste]] · [[lezioni|Indice]] · [[operazioni-a-indirizzamento-diretto|Operazioni a indirizzamento diretto]] →
<!-- nav:fine -->
