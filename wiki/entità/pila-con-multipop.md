---
tipo: entità
categoria: struttura-dati
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=7", "17 - Analisi ammortizzata.pdf#page=8", "17 - Analisi ammortizzata.pdf#page=9", "17 - Analisi ammortizzata.pdf#page=10", "17 - Analisi ammortizzata.pdf#page=18", "17 - Analisi ammortizzata.pdf#page=19", "17 - Analisi ammortizzata.pdf#page=23", "17 - Analisi ammortizzata.pdf#page=26"]
---

# Pila con MULTIPOP

## Cos'è · [[17 - Analisi ammortizzata.pdf#page=7|p. 7]]

Una [[pila]] (LIFO) con una operazione in più, **`MULTIPOP(k)`**, che rimuove dalla cima **al più $k$ elementi**. È l'esempio più semplice in cui il costo di una operazione dipende dallo stato e il caso peggiore singolo è molto più grande del costo medio. La pila parte **vuota**; $s$ indica il numero di elementi presenti.

## Rappresentazione in memoria

Come ogni [[pila]]: un array con un contatore della cima, o una lista. Qui conta solo il **numero di eventi elementari** (inserimenti e rimozioni effettive), il modello di costo della slide.

## Operazioni · [[17 - Analisi ammortizzata.pdf#page=7|p. 7]]

| Operazione | Cosa fa | Costo reale |
|---|---|---|
| `PUSH(x)` | inserisce $x$ in cima | 1 |
| `POP()` su pila non vuota | rimuove la cima | 1 |
| `MULTIPOP(k)` | rimuove fino a $k$ elementi dalla cima | $\min(k, s)$ |

```
MULTIPOP(S, k)
1  while not STACK-EMPTY(S) and k > 0
2      POP(S)
3      k ← k − 1
```

> 📚 Fonte esterna: le slide definiscono solo il modello di costo; lo pseudocodice di `MULTIPOP` è quello del libro di testo (Cormen, 3ª ed., cap. 17, «Analisi ammortizzata»), nelle convenzioni del corso. Il ciclo esegue $\min(k, s)$ iterazioni, ognuna una `POP`: il costo $\min(k, s)$.

## Invarianti della struttura

$0 \le s$ (mai negativo); ogni `PUSH` aumenta $s$ di 1, ogni rimozione lo diminuisce. Per l'analisi: **$s$ è il numero di monete** (accantonamento) e il **potenziale** $\Phi = s$ (potenziale).

## Esempio di esecuzione · [[17 - Analisi ammortizzata.pdf#page=8|p. 8]], [[17 - Analisi ammortizzata.pdf#page=19|19]]

![[animazione-pila-con-multipop.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) sull'istanza di p. 8: 4 `PUSH` (A, B, C, D) seguite da due `MULTIPOP(3)`. Per ogni operazione si vedono il costo reale, la tariffa dell'accantonamento, la variazione di potenziale $\Delta\Phi$, il costo ammortizzato $\hat c$, le monete sugli elementi, il credito e il costo reale cumulato.

| Operazione | Pila dopo | Costo reale $c$ | Tariffa | $\Delta\Phi$ | $\hat c = c + \Delta\Phi$ |
|---|---|---|---|---|---|
| `PUSH A` | A | 1 | 2 | $+1$ | 2 |
| `PUSH B` | A B | 1 | 2 | $+1$ | 2 |
| `PUSH C` | A B C | 1 | 2 | $+1$ | 2 |
| `PUSH D` | A B C D | 1 | 2 | $+1$ | 2 |
| `MULTIPOP(3)` | A | 3 | 0 | $-3$ | 0 |
| `MULTIPOP(3)` | (vuota) | 1 | 0 | $-1$ | 0 |
| **totale** | | **8** | **8** | | **8** |

6 operazioni, 8 eventi elementari: la seconda `MULTIPOP(3)` rimuove solo 1 elemento perché non può rimuovere quelli già rimossi.

## Costo di una sequenza (derivazioni)

Costo totale di $n$ operazioni su pila inizialmente vuota: $S(n) \le 2n$, quindi **$O(1)$ ammortizzato** per operazione — anche se una singola `MULTIPOP` può costare $\Theta(n)$. Tre dimostrazioni:

| Metodo | Idea | Dove |
|---|---|---|
| Aggregazione | inserimenti $p \ge$ rimozioni $r$, $S = p + r \le 2p \le 2n$ | [[metodo-dell-aggregazione]] |
| Accantonamento | `PUSH` paga 2, `POP`/`MULTIPOP` pagano 0 | [[metodo-dell-accantonamento]] |
| Potenziale | $\Phi$ = numero di elementi | [[metodo-del-potenziale]] |

Il limite **ingenuo** $n \cdot n = O(n^2)$ (massimo costo singolo per numero di chiamate) è corretto ma non stretto; quello vero è **stretto** ($n$ `PUSH` costano $n$).

## Connessioni

- [[pila]]: struttura di base; [[analisi-ammortizzata]]: la tecnica.

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 4 di 8** · ← [[metodo-dell-aggregazione|Metodo dell'aggregazione]] · [[lezioni|Indice]] · [[contatore-binario|Contatore binario (INCREMENT)]] →
<!-- nav:fine -->
