---
tipo: entità
categoria: algoritmo
paradigma: "[[divide-et-impera]] + [[multithreading-dinamico]]"
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=37", "16 - Algoritmi paralleli.pdf#page=38"]
---

# P-Merge-Sort (Merge Sort parallelo con P-Merge)

## Problema risolto · [[16 - Algoritmi paralleli.pdf#page=37|p. 37]]

Ordinare $A[p..r]$ con un algoritmo basato su [[merge-sort]] in cui **sia le due chiamate ricorsive sia la fusione** sono parallele. A differenza di [[merge-sort-parallelo]] (Merge-Sort′), riceve come argomento un sottoarray $B$ che conterrà **l'array ordinato** (a partire dall'indice $s$): l'ordinamento non è sul posto.

## Idea

Le due metà si ordinano **in parallelo** in un array temporaneo $T$ (dove, dopo il `sync`, stanno due sottoarray ordinati adiacenti), poi [[p-merge]] li fonde in $B$ con durata solo polilogaritmica. Così sparisce il collo di bottiglia della fusione seriale di Merge-Sort′.

## Pseudocodice · [[16 - Algoritmi paralleli.pdf#page=37|p. 37]]

```
P-Merge-Sort(A, p, r, B, s)
1   n ← r−p+1
2   if n = 1
3       B[s] ← A[p]
4   else sia T[1..n] un nuovo array
5        q ← ⌊(p+r)/2⌋
6        q′ ← q−p+1
7        spawn P-Merge-Sort(A, p, q, T, 1)
8        P-Merge-Sort(A, q+1, r, T, q′+1)
9        sync
10       P-Merge(T, 1, q′, q′+1, n, B, s)
```

(Righe numerate da me.) $T[1..n]$ è un array **temporaneo** che contiene i due sottoarray ordinati: $T[1..q']$ (la prima metà, $q' = q - p + 1$ elementi) e $T[q'+1..n]$ (la seconda metà).

## Esempio di esecuzione · [[16 - Algoritmi paralleli.pdf#page=37|p. 37]], [[16 - Algoritmi paralleli.pdf#page=38|38]]

![[animazione-p-merge-sort.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) su $A = \langle 5, 2, 4, 6, 1, 3, 7, 8 \rangle$ (istanza mia): l'albero di ricorsione con lavoro $W$ e durata $D$ di ogni sottoproblema, dove il costo di ogni `P-Merge` è **contato eseguendolo davvero** ([[algoritmi_paralleli.py]]). Alla radice $W = 50$, $D = 21$.

Con $n = 8$ il lavoro è maggiore di quello di Merge-Sort′ (50 contro 32): la fusione parallela ha una costante più alta. Il vantaggio si vede per $n$ grande: per $n = 4096$, parallelismo $\approx 219$ contro $\approx 6{,}5$ di Merge-Sort′ ([[algoritmi_paralleli.py]]).

## Correttezza

Per induzione su $n$: per $n = 1$ copia l'unico elemento in $B[s]$. Per $n > 1$, per ipotesi induttiva $T[1..q']$ e $T[q'+1..n]$ contengono gli elementi delle due metà **ordinati** (le due chiamate scrivono in zone disgiunte di $T$); per la correttezza di [[p-merge]], $B[s..s+n-1]$ contiene la loro fusione ordinata.

## Complessità · [[16 - Algoritmi paralleli.pdf#page=38|p. 38]]

### Derivazione — Lavoro $\mathrm{PMS}_1(n) = \Theta(n \lg n)$ · [[16 - Algoritmi paralleli.pdf#page=38|p. 38]]
**Fonte:** slide
**Si parte da:** il lavoro somma le due chiamate ricorsive e il lavoro di P-Merge ($\mathrm{PM}_1(n) = \Theta(n)$, [[p-merge]])

$$
\begin{aligned}
\mathrm{PMS}_1(n) &= 2\,\mathrm{PMS}_1(n/2) + \mathrm{PM}_1(n) && \text{due metà} + \text{P-Merge} \\
&= 2\,\mathrm{PMS}_1(n/2) + \Theta(n) && \mathrm{PM}_1(n) = \Theta(n) \\
&= \Theta(n \lg n) && \text{uguale a [[merge-sort]]: [[teorema-dell-esperto]] caso 2}
\end{aligned}
$$

### Derivazione — Durata $\mathrm{PMS}_\infty(n) = \Theta(\lg^3 n)$ · [[16 - Algoritmi paralleli.pdf#page=38|p. 38]]
**Fonte:** slide (risultato; «non si può applicare il teorema dell'esperto, ma si può dimostrare»)
**Si parte da:** le due chiamate ricorsive operano **in parallelo** e hanno **costo uguale**: si conta una sola; poi si aggiunge la durata di P-Merge

$$
\mathrm{PMS}_\infty(n) = \mathrm{PMS}_\infty(n/2) + \mathrm{PM}_\infty(n) = \mathrm{PMS}_\infty(n/2) + \Theta(\lg^2 n)
$$

Il teorema dell'esperto non si applica ($a = 1$, $n^{\log_2 1} = 1$, $f(n) = \lg^2 n$ non polinomiale). Si risolve **srotolando**, con $n = 2^m$ (così $\lg n = m$) e $\mathrm{PM}_\infty(k) \le d \lg^2 k$:

$$
\begin{aligned}
\mathrm{PMS}_\infty(2^m) &= \mathrm{PMS}_\infty(2^{m-1}) + d\,m^2 && \lg^2(2^m) = m^2 \\
&= \mathrm{PMS}_\infty(2^{m-2}) + d\,(m-1)^2 + d\,m^2 && \text{sostituisco di nuovo} \\
&= \dots = \mathrm{PMS}_\infty(1) + d \sum_{j=1}^{m} j^2 && m \text{ passi fino al caso base} \\
&= \Theta(1) + d\,\frac{m(m+1)(2m+1)}{6} && \text{somma dei quadrati} \\
&= \Theta(m^3) = \Theta(\lg^3 n) && m = \lg n
\end{aligned}
$$

Il limite inferiore segue allo stesso modo da $\mathrm{PM}_\infty(k) = \Omega(\lg^2 k)$ (che la slide afferma: ❓ [[p-merge]] spiega cosa è dimostrato e cosa è dato).

> 🧩 Derivazione mia: la slide non mostra lo srotolamento; la somma $\sum j^2$ è quella dei quadrati dei logaritmi dei livelli.

### Derivazione — Parallelismo $\Theta(n/\lg^2 n)$ e confronto · [[16 - Algoritmi paralleli.pdf#page=38|p. 38]]
**Fonte:** slide

$$
\frac{\mathrm{PMS}_1(n)}{\mathrm{PMS}_\infty(n)} = \frac{\Theta(n \lg n)}{\Theta(\lg^3 n)} = \Theta\!\left(\frac{n}{\lg^2 n}\right)
$$

«...che è molto migliore di quello di Merge-Sort′ ($\Theta(\lg n)$)».

| | Lavoro | Durata | Parallelismo |
|---|---|---|---|
| [[merge-sort]] (seriale) | $\Theta(n \lg n)$ | $\Theta(n \lg n)$ | $\Theta(1)$ |
| [[merge-sort-parallelo]] (Merge-Sort′) | $\Theta(n \lg n)$ | $\Theta(n)$ | $\Theta(\lg n)$ |
| P-Merge-Sort | $\Theta(n \lg n)$ | $\Theta(\lg^3 n)$ | $\Theta(n / \lg^2 n)$ |

**Sanity check** ([[algoritmi_paralleli.py]], input casuali): lavoro$/(n\lg n)$ vale 2,0 circa per ogni $n$ ($\Theta(n \lg n)$); durata$/\lg^3 n$ scende da 0,78 ($n = 8$) a 0,27 ($n = 4096$) — resta limitata da una costante, coerente col limite superiore $O(\lg^3 n)$ (non verifica $\Omega$: gli input casuali non sono il caso peggiore).

## Proprietà

Lavoro **ottimo** (uguale a quello seriale) e parallelismo quasi lineare: è l'esempio della lezione di un algoritmo parallelo *efficiente*, in contrasto con [[p-fib]], che ha tanto parallelismo ma lavoro esponenziale.

## Connessioni

- [[merge-sort-parallelo]]: stessa struttura con `Merge` seriale.
- [[p-merge]], [[ricerca-binaria]]: componenti.
- [[lavoro-durata-parallelismo]]: le tre misure usate nell'analisi.

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 10 di 10** · ← [[ricerca-binaria|Ricerca binaria (Binary-Search, versione di P-Merge)]] · [[lezioni|Indice]] · [[lezione-17-analisi-ammortizzata|Lezione 17: introduzione e riepilogo]] →
<!-- nav:fine -->
