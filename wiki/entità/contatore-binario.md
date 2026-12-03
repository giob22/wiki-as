---
tipo: entità
categoria: algoritmo
paradigma: "[[analisi-ammortizzata]] (esempio guida)"
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=11", "17 - Analisi ammortizzata.pdf#page=12", "17 - Analisi ammortizzata.pdf#page=13", "17 - Analisi ammortizzata.pdf#page=14", "17 - Analisi ammortizzata.pdf#page=15", "17 - Analisi ammortizzata.pdf#page=16", "17 - Analisi ammortizzata.pdf#page=21", "17 - Analisi ammortizzata.pdf#page=27", "17 - Analisi ammortizzata.pdf#page=47"]
---

# Contatore binario (INCREMENT)

## Problema risolto · [[17 - Analisi ammortizzata.pdf#page=11|p. 11]]

- **Input:** un contatore crescente su $k$ bit, $A[0..k-1]$, **modulo $2^k$**; $A[0]$ è il **bit meno significativo**.
- **Output:** lo stesso contatore con il valore incrementato di 1 (da `1111` si torna a `0000`).

> ⚠️ Convenzione: questo pseudocodice indicizza $A$ **da 0** e usa `:` per i blocchi; le [[pseudocodice|convenzioni del corso]] indicizzano da 1. Qui si riporta la versione della fonte; nel wiki «$A[0]$» è il bit meno significativo.

## Idea

Per sommare 1 in binario: i bit 1 meno significativi diventano 0 (riporto) e il primo bit 0 diventa 1. Il costo dipende dal **numero di riporti**: da `0111` a `1000` si invertono 4 bit; da `0110` a `0111` uno solo.

## Pseudocodice · [[17 - Analisi ammortizzata.pdf#page=11|p. 11]]

```
INCREMENT(A)
1  i ← 0
2  while i < k and A[i] = 1
3      A[i] ← 0
4      i ← i + 1
5  if i < k
6      A[i] ← 1
```

(Numerazione delle righe mia.) **Modello di costo:** ogni inversione di bit costa 1; il costo del controllo del ciclo è dello stesso ordine.

## Esempio di esecuzione · [[17 - Analisi ammortizzata.pdf#page=12|p. 12]], [[17 - Analisi ammortizzata.pdf#page=14|14]]

![[animazione-contatore-binario.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) sull'istanza di p. 14: contatore a 4 bit, inizialmente `0000`, 8 incrementi consecutivi. Ogni inversione è un fotogramma; si vedono il valore, il numero di bit a 1 (potenziale $\Phi$), il costo reale cumulato $S$ e per ogni incremento $t$ reset, $s$ set, $c$ e $\hat c$.

Tabella dei **8 incrementi** (slide p. 14; la colonna *Flip* è il costo della singola operazione, non cumulativo):

| Incremento | Da → a | Flip $c$ | Reset $t$ | Set $s$ | $\hat c = 2s$ |
|---|---|---|---|---|---|
| 1 | `0000` → `0001` | 1 | 0 | 1 | 2 |
| 2 | `0001` → `0010` | 2 | 1 | 1 | 2 |
| 3 | `0010` → `0011` | 1 | 0 | 1 | 2 |
| 4 | `0011` → `0100` | 3 | 2 | 1 | 2 |
| 5 | `0100` → `0101` | 1 | 0 | 1 | 2 |
| 6 | `0101` → `0110` | 2 | 1 | 1 | 2 |
| 7 | `0110` → `0111` | 1 | 0 | 1 | 2 |
| 8 | `0111` → `1000` | 4 | 3 | 1 | 2 |
| **totale** | | **15** | 7 | 8 | 16 |

Totale dopo 8 incrementi: **15** (non $8 \times 4 = 32$). Anche `1111 → 0000` costa 4: l'overflow non è l'unico caso costoso (slide p. 12).

## Correttezza

Invariante del ciclo `while` ([[invariante-di-ciclo]]): all'inizio di ogni iterazione $A[0..i-1]$ erano tutti 1 prima della chiamata e ora sono tutti 0, e $A[i..k-1]$ è invariato. Inizializzazione: $i = 0$, insieme vuoto. Conservazione: la riga 3 azzera $A[i]$ (che era 1 per il test) e la riga 4 avanza. Conclusione: il ciclo esce con $i = k$ (tutti 1, overflow: il contatore diventa tutti 0) oppure con $A[i] = 0$, che la riga 6 porta a 1: il valore aumenta di $-\sum_{j<i} 2^j + 2^i = 1$ (si tolgono $2^i - 1$ dai bit azzerati e si aggiunge $2^i$).

## Complessità · [[17 - Analisi ammortizzata.pdf#page=13|p. 13]]–[[17 - Analisi ammortizzata.pdf#page=16|16]], [[17 - Analisi ammortizzata.pdf#page=21|21]], [[17 - Analisi ammortizzata.pdf#page=27|27]]

- **Caso peggiore di un incremento:** $k$ inversioni (tutti i bit): $\Theta(k)$. Il limite ingenuo su $n$ incrementi è $n \cdot k$.
- **Sequenza di $n$ incrementi da zero:** $S(n) < 2n$, cioè **$O(1)$ ammortizzato**; $S(n) \ge n$ (ogni incremento inverte almeno $A[0]$). Dimostrato con i tre metodi:

| Metodo | Idea | Dove |
|---|---|---|
| Aggregazione | il bit $j$ cambia ogni $2^j$ incrementi: $S(n) = \sum_j \lfloor n/2^j \rfloor < 2n$ | [[metodo-dell-aggregazione]] |
| Accantonamento | set tariffa 2, reset tariffa 0: ogni bit a 1 ha una moneta; $\hat c \le 2$ | [[metodo-dell-accantonamento]] |
| Potenziale | $\Phi$ = numero di bit a 1: $\hat c = 2s \le 2$ | [[metodo-del-potenziale]] |

- **Stato iniziale arbitrario** (appendice p. 47): $S(n) \le 2n + b_0 \le 2n + k$; se $k = O(n)$, $O(n)$ qualunque sia lo stato iniziale ([[metodo-del-potenziale]]).

## Proprietà

Tempo ammortizzato costante pur con operazioni singole fino a $\Theta(k)$; per questo l'esempio è il primo da sapere dell'analisi ammortizzata.

## Connessioni

- [[analisi-ammortizzata]], [[pila-con-multipop]] (l'altro esempio guida).

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 5 di 8** · ← [[pila-con-multipop|Pila con MULTIPOP]] · [[lezioni|Indice]] · [[metodo-dell-accantonamento|Metodo dell'accantonamento (o dei crediti)]] →
<!-- nav:fine -->
