---
tipo: entità
categoria: algoritmo
paradigma: "[[divide-et-impera]] + [[multithreading-dinamico]]"
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=29"]
---

# Merge-Sort′ (Merge Sort parallelo con Merge seriale)

## Problema risolto · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]

Ordinare $A[p..r]$, come [[merge-sort]]; qui la sola modifica è che **la prima delle due chiamate ricorsive è generata con `spawn`**. Essendo [[merge-sort]] basato sul divide et impera, si presta bene a una implementazione multithread: le due metà sono indipendenti.

## Idea

Le due metà $A[p..q]$ e $A[q+1..r]$ si ordinano **contemporaneamente**; solo dopo il `sync` si fondono con la procedura `Merge` **seriale** di [[merge]]. Il tempo è limitato dal passo `Merge`, che resta sequenziale su $n$ elementi: è proprio ciò che [[p-merge]] cercherà di eliminare.

## Pseudocodice · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]

```
Merge-Sort′(A, p, r)
1  if p < r
2      then q ← ⌊(p+r)/2⌋
3           spawn Merge-Sort(A, p, q)
4           Merge-Sort(A, q+1, r)
5           sync
6           Merge(A, p, q, r)
```

> ⚠️ Contraddizione (refuso nella slide): nelle righe 3 e 4 la slide (testo di p. 29) scrive `Merge-Sort` senza apice, ma le chiamate ricorsive devono essere a **Merge-Sort′** (la versione con `spawn`), altrimenti il parallelismo si ferma al primo livello. Lo si deduce dall'analisi della slide, che usa la ricorrenza $\mathrm{MS}'_\infty(n) = \mathrm{MS}'_\infty(n/2) + \Theta(n)$ per ogni livello.

## Esempio di esecuzione · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]

![[animazione-merge-sort-parallelo.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) su $A = \langle 5, 2, 4, 6, 1, 3, 7, 8 \rangle$ (istanza mia): albero di ricorsione con lavoro $W$ e durata $D$ di ogni sottoproblema nel modello «`Merge` di $n$ elementi costa $n$, una foglia costa 1». Alla radice $W = 32$, $D = 15$, parallelismo $32/15 \approx 2{,}13$ ([[algoritmi_paralleli.py]]).

| Sottoproblema | $n$ | lavoro $W$ | durata $D$ |
|---|---|---|---|
| foglia | 1 | 1 | 1 |
| 2 elementi | 2 | $1 + 1 + 2 = 4$ | $\max(1,1) + 2 = 3$ |
| 4 elementi | 4 | $4 + 4 + 4 = 12$ | $3 + 4 = 7$ |
| 8 elementi | 8 | $12 + 12 + 8 = 32$ | $7 + 8 = 15$ |

## Correttezza

Come [[merge-sort]]: per induzione, dopo il `sync` le due metà sono ordinate (ipotesi induttiva) e `Merge` produce l'array ordinato. `spawn` e `sync` non cambiano il risultato: le due chiamate lavorano su parti **disgiunte** di $A$.

## Complessità · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]

### Derivazione — Lavoro $\mathrm{MS}'_1(n) = \Theta(n \lg n)$ · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]
**Fonte:** slide
**Si parte da:** [[lavoro-durata-parallelismo]]: il lavoro **somma** tutti i costi (le due chiamate ricorsive e il `Merge`)

$$
\begin{aligned}
\mathrm{MS}'_1(n) &= 2\,\mathrm{MS}'_1(n/2) + \Theta(n) && \text{due metà} + \text{Merge seriale} \\
&= \Theta(n \lg n) && \text{[[teorema-dell-esperto]], caso 2: } a = 2,\ b = 2,\ n^{\log_b a} = n = \Theta(f(n))
\end{aligned}
$$

È lo stesso lavoro di [[merge-sort]]: la parallelizzazione non aggiunge lavoro asintoticamente.

### Derivazione — Durata $\mathrm{MS}'_\infty(n) = \Theta(n)$ · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]
**Fonte:** slide
**Si parte da:** le due chiamate procedono insieme e hanno la stessa dimensione, quindi la durata è quella di **una sola** chiamata, più il `Merge` seriale

$$
\begin{aligned}
\mathrm{MS}'_\infty(n) &= \mathrm{MS}'_\infty(n/2) + \Theta(n) && \max \text{ di due durate uguali} + \text{Merge} \\
&\le c\,n + c\,\tfrac n2 + c\,\tfrac n4 + \dots + c && \text{espando fino al caso base} \\
&\le c\,n \sum_{k \ge 0} 2^{-k} = 2c\,n && \text{serie geometrica di ragione } 1/2 \\
&= \Theta(n) && \text{e } \ge c\,n \text{ per il primo termine}
\end{aligned}
$$

(Equivalentemente, teorema dell'esperto caso 3 con $a = 1$, $b = 2$, $f(n) = \Theta(n)$ e $f(n/2) = f(n)/2$.) **Sanity check:** le durate dell'esempio, 1, 3, 7, 15, sono $2n - 1$ per $n = 1, 2, 4, 8$: lineari.

### Derivazione — Parallelismo $\Theta(\lg n)$ · [[16 - Algoritmi paralleli.pdf#page=29|p. 29]]
**Fonte:** slide

$$
\frac{\mathrm{MS}'_1(n)}{\mathrm{MS}'_\infty(n)} = \frac{\Theta(n \lg n)}{\Theta(n)} = \Theta(\lg n)
$$

Il parallelismo **non è elevato**: cresce solo come $\lg n$. Anche con infiniti processori il `Merge` seriale (lineare) fa da collo di bottiglia. **Sanity check:** il codice dà parallelismo 2,13 per $n = 8$; 5,50 per $n = 1024$; 6,50 per $n = 4096$ — cresce lentissimo (circa $\lg n / 2$).

## Proprietà

Il collo di bottiglia è il `Merge` seriale. Rendere **parallelo anche il `Merge`** è il passo successivo: → [[p-merge]] e [[p-merge-sort]], con parallelismo $\Theta(n/\lg^2 n)$.

## Connessioni

- [[merge-sort]], [[merge]]: versione seriale.
- [[p-merge-sort]]: versione con `Merge` parallelo; confronto dei parallelismi.
- [[equazioni-di-ricorrenza]], [[teorema-dell-esperto]].

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 7 di 10** · ← [[p-fib|P-FIB (Fibonacci parallelo)]] · [[lezioni|Indice]] · [[p-merge|P-Merge (fusione parallela)]] →
<!-- nav:fine -->
