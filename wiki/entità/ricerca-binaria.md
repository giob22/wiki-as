---
tipo: entità
categoria: algoritmo
paradigma: "[[divide-et-impera]] (dimezzamento dell'intervallo)"
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=33"]
---

# Ricerca binaria (Binary-Search, versione di P-Merge)

## Problema risolto · [[16 - Algoritmi paralleli.pdf#page=33|p. 33]]

Versione usata da [[p-merge]]: non cerca se $x$ *c'è*, ma **dove inserirlo**.

- **Input:** un sottoarray **ordinato** $T[p..r]$ e una chiave $x$.
- **Output:**
  - $p$, se $T[p..r]$ è vuoto ($r < p$) oppure $x \le T[p]$;
  - altrimenti il **massimo indice $q$** con $p < q \le r+1$ tale che $T[q-1] < x$.

Equivalentemente: $q$ è l'indice del **primo elemento $\ge x$** (o $r+1$ se tutti gli elementi sono $< x$). È la posizione in cui $x$ andrebbe inserito mantenendo l'ordine, **prima** degli eventuali elementi uguali a $x$.

## Idea

Si tiene un intervallo $[low, high)$ che contiene sicuramente la risposta e lo si **dimezza** a ogni passo guardando l'elemento di mezzo: se $x \le T[mid]$ la risposta è $\le mid$ (si porta $high$ a $mid$); altrimenti è $> mid$ (si porta $low$ a $mid+1$).

## Pseudocodice · [[16 - Algoritmi paralleli.pdf#page=33|p. 33]]

```
Binary-Search(x, T, p, r)
1  low ← p
2  high ← max(p, r+1)
3  while low < high
4      mid ← ⌊(low + high)/2⌋
5      if x ≤ T[mid]
6          high ← mid
7      else low ← mid + 1
8  return high
```

La riga 2 gestisce il sottoarray vuoto: se $r < p$ si ha $high = p = low$, il ciclo non parte e si restituisce $p$ come richiesto.

## Esempio di esecuzione · [[16 - Algoritmi paralleli.pdf#page=33|p. 33]]

![[animazione-ricerca-binaria.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) con istanza mia (la slide non ha un esempio): $T = \langle 3, 5, 5, 8, 13, 21 \rangle$ con $x = 6$, indici da 1. Si vede l'intervallo $[low, high)$ dimezzarsi e la risposta $q = 4$.

Traccia di `Binary-Search(6, T, 1, 6)`:

| Iterazione | $low$ | $high$ | $mid$ | $T[mid]$ | $x \le T[mid]$? | Effetto |
|---|---|---|---|---|---|---|
| 1 | 1 | 7 | 4 | 8 | sì | $high \leftarrow 4$ |
| 2 | 1 | 4 | 2 | 5 | no | $low \leftarrow 3$ |
| 3 | 3 | 4 | 3 | 5 | no | $low \leftarrow 4$ |
| — | 4 | 4 | | | esce | restituisce 4 |

Risultato 4: $T[3] = 5 < 6 \le 8 = T[4]$. Altri casi ([[algoritmi_paralleli.py]]): $x = 1 \to 1$; $x = 5 \to 2$ (primo 5); $x = 21 \to 6$; $x = 40 \to 7 = r+1$.

## Correttezza

**Invariante di ciclo** ([[invariante-di-ciclo]]), all'inizio di ogni iterazione:

$$
p \le low \le high \le \max(p, r+1) \quad\text{e}\quad \text{ogni } T[i] < x \text{ per } i \in [p, low-1], \quad \text{ogni } T[i] \ge x \text{ per } i \in [high, r]
$$

- **Inizializzazione:** $low = p$, $high = \max(p, r+1)$: i due insiemi di indici sono vuoti, l'invariante vale a vuoto.
- **Conservazione:** sia $low \le mid < high$. Se $x \le T[mid]$, per l'ordinamento tutti gli elementi in $[mid, high-1]$ sono $\ge T[mid] \ge x$: porre $high \leftarrow mid$ conserva «$T[i] \ge x$ per $i \ge high$». Altrimenti $T[mid] < x$ e tutti gli elementi in $[low, mid]$ sono $\le T[mid] < x$: porre $low \leftarrow mid + 1$ conserva «$T[i] < x$ per $i < low$». Gli indici restano nei limiti perché $low \le mid < high$.
- **Conclusione:** il ciclo termina con $low = high$; l'invariante dice che gli elementi prima di $high$ sono $< x$ e quelli da $high$ in poi sono $\ge x$: $high$ è esattamente l'indice richiesto (con $T$ vuoto o $x \le T[p]$ restituisce $p$).

## Complessità · [[16 - Algoritmi paralleli.pdf#page=33|p. 33]]

### Derivazione — $\Theta(\lg n)$ con $n = r - p + 1$ · [[16 - Algoritmi paralleli.pdf#page=33|p. 33]]
**Fonte:** slide (risultato dato)
**Si parte da:** il numero di elementi ancora da esaminare è $high - low$

$$
\begin{aligned}
m_0 &= high - low = n && \text{(per } n \ge 1\text{; per } n = 0 \text{ il ciclo non parte)} \\
m_{k+1} &\le \lfloor m_k / 2 \rfloor && mid \text{ divide } [low, high) \text{ in due parti di } \lfloor m_k/2\rfloor \text{ e } \lceil m_k/2\rceil{-}1 \text{ al più; il caso più sfavorevole tiene la parte maggiore} \\
m_k &\le n / 2^k && \text{per induzione} \\
m_k < 1 &\iff k > \lg n && \text{il ciclo si ferma appena } m_k = 0
\end{aligned}
$$

Il ciclo esegue **al più $\lfloor \lg n \rfloor + 1$ iterazioni**, ognuna a costo costante: $O(\lg n)$. Dall'altro lato, ogni iterazione lascia almeno $\lceil m/2 \rceil - 1 \ge m/2 - 1$ elementi e non c'è uscita anticipata (il ciclo si ferma solo con $low = high$), quindi servono anche **almeno circa $\lg n$ iterazioni**: il costo è $\Theta(\lg n)$ in ogni caso ([[logaritmi-nell-analisi]]).

**Sanity check:** per $n = 6$ le iterazioni sono 3 $= \lfloor \lg 6 \rfloor + 1$ (traccia sopra).

## Connessioni

- [[p-merge]]: la usa per trovare dove la mediana $x$ si colloca nell'altro sottoarray.
- [[divide-et-impera]], [[logaritmi-nell-analisi]].

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 9 di 10** · ← [[p-merge|P-Merge (fusione parallela)]] · [[lezioni|Indice]] · [[p-merge-sort|P-Merge-Sort (Merge Sort parallelo con P-Merge)]] →
<!-- nav:fine -->
