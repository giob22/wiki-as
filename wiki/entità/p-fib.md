---
tipo: entità
categoria: algoritmo
paradigma: "[[multithreading-dinamico]] (spawn e sync)"
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=14", "16 - Algoritmi paralleli.pdf#page=16", "16 - Algoritmi paralleli.pdf#page=18", "16 - Algoritmi paralleli.pdf#page=23", "16 - Algoritmi paralleli.pdf#page=24", "16 - Algoritmi paralleli.pdf#page=25", "16 - Algoritmi paralleli.pdf#page=26", "16 - Algoritmi paralleli.pdf#page=27", "16 - Algoritmi paralleli.pdf#page=28"]
---

# P-FIB (Fibonacci parallelo)

## Problema risolto · [[16 - Algoritmi paralleli.pdf#page=14|p. 14]]

Lo stesso di [[fibonacci-ricorsivo]]: dato $n \ge 0$, calcolare $F_n$; l'unica differenza è che la prima delle due chiamate ricorsive viene **generata con `spawn`**, in modo che possa andare in parallelo con la seconda.

## Idea

`FIB(n−1)` e `FIB(n−2)` sono **indipendenti**: nessuna usa il risultato dell'altra. Quindi si può far partire `FIB(n−1)` in un altro thread (`spawn`), proseguire nello stesso thread con `FIB(n−2)`, e solo dopo aver ricevuto entrambi i risultati (`sync`) sommare.

## Pseudocodice · [[16 - Algoritmi paralleli.pdf#page=14|p. 14]]

```
P-FIB(n)
1  if n ≤ 1
2      return n
3  else x ← spawn P-FIB(n−1)
4       y ← P-FIB(n−2)
5       sync
6       return x+y
```

`sync` (riga 5) è indispensabile: senza di esso `x` potrebbe non essere ancora pronto quando si calcola `x+y`. Togliendo `spawn` e `sync` si riottiene [[fibonacci-ricorsivo]].

## Esempio di esecuzione · [[16 - Algoritmi paralleli.pdf#page=16|p. 16]], [[16 - Algoritmi paralleli.pdf#page=18|18]], [[16 - Algoritmi paralleli.pdf#page=23|23]]

![[animazione-p-fib.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) su $n = 4$ con $P = 2$ processori (la slide non fissa $P$): lo scheduler goloso di [[algoritmi_paralleli.py]] esegue il DAG di 17 strand della slide; ogni passo mostra quali strand vanno su quale processore, quali sono pronti e quali già eseguiti. Si vede che con $P = 2$ servono 10 istanti (speedup $17/10 = 1{,}7$) e che con più processori non si scende sotto 8.

Il **DAG di calcolo** di `P-FIB(4)` ha 17 strand, il cammino critico ne ha 8 (derivazioni in [[dag-di-calcolo]]); quindi **lavoro $T_1 = 17$, durata $T_\infty = 8$, parallelismo $17/8 = 2{,}125$** (slide p. 23): non si può ottenere uno speedup molto più che doppio con nessun numero di processori.

![[16-algoritmi-paralleli-p18-dag-p-fib-4.png]]
*DAG di P-FIB(4) con cammino critico in rosso (slide p. 18).*

## Correttezza

Identica a quella di [[fibonacci-ricorsivo]]: `spawn` cambia **quando** si esegue `P-FIB(n−1)`, non **cosa** calcola; `sync` garantisce che `x` e `y` siano definiti prima della riga 6. Perciò il risultato coincide con quello della versione seriale (elisione seriale, [[multithreading-dinamico]]).

## Complessità · [[16 - Algoritmi paralleli.pdf#page=24|p. 24]]–[[16 - Algoritmi paralleli.pdf#page=27|27]]

### Derivazione — Lavoro $T_1(n) = \Theta(\varphi^n)$ · [[16 - Algoritmi paralleli.pdf#page=24|p. 24]]
**Fonte:** slide (risultato dato)
**Si parte da:** [[lavoro-durata-parallelismo]]: con **un solo processore** le due chiamate ricorsive vengono eseguite **in sequenza**, quindi i lavori si **sommano**

$$
T_1(n) = T_1(n-1) + T_1(n-2) + \Theta(1)
$$

Il $\Theta(1)$ è il costo del test, di `spawn`, di `sync` e della somma. È **la stessa ricorrenza del Fibonacci seriale**, risolta in [[fibonacci-ricorsivo]] (sostituzione $U = T + c$ e formula di Binet):

$$
T_1(n) = \Theta(\varphi^n), \qquad \varphi = \frac{1 + \sqrt 5}{2} \approx 1{,}618
$$

**Sanity check:** strand contati su DAG reali ([[algoritmi_paralleli.py]]): $T_1(n) = 5, 9, 17, 29, 49, 81, 133, 217, 353$ per $n = 2, \dots, 10$; ogni valore è la somma dei due precedenti più 3 (per esempio $17 = 9 + 5 + 3$), come dice la ricorrenza con $\Theta(1) = 3$ strand.

### Derivazione — Durata $T_\infty(n) = \Theta(n)$ · [[16 - Algoritmi paralleli.pdf#page=25|p. 25]], [[16 - Algoritmi paralleli.pdf#page=26|26]]
**Fonte:** slide (risultato dato, con tre passaggi di espansione)
**Si parte da:** con **processori illimitati** le due chiamate procedono contemporaneamente; il `sync` attende la più lenta, quindi le durate si combinano con il **massimo**

$$
T_\infty(n) = \max\{T_\infty(n-1),\, T_\infty(n-2)\} + \Theta(1)
$$

I costi costanti di `spawn` e `sync` sono inclusi nel $\Theta(1)$ (schema concettuale della slide p. 25). Il ramo più lungo è quello di dimensione $n-1$, perché $T_\infty$ è non decrescente (modello a costo unitario):

$$
\begin{aligned}
T_\infty(n) &= T_\infty(n-1) + c && \max \text{ raggiunto dal ramo } n-1 \\
&= T_\infty(n-2) + 2c && \text{sostituisco } T_\infty(n-1) = T_\infty(n-2) + c \\
&= T_\infty(n-3) + 3c && \text{idem} \\
&= \dots \\
&= T_\infty(1) + (n-1)\,c && n-1 \text{ passi, fino al caso base} \\
&= \Theta(n) && T_\infty(1) = \Theta(1)
\end{aligned}
$$

> 🧩 Derivazione mia (esattezza): in questa lezione il $c$ dello strand è 2: dal DAG, $T_\infty(n) = 2n$ per $n \ge 2$ ([[dag-di-calcolo]]: $D(n) = D(n-1) + 2$ quando il ramo dello spawn domina).

**Il lavoro è esponenziale ($\varphi^n$), il cammino critico è lineare.**
**Ipotesi:** modello a costo unitario; trascurati costi di creazione dei thread.

### Derivazione — Parallelismo $\Theta(\varphi^n / n)$ · [[16 - Algoritmi paralleli.pdf#page=27|p. 27]]
**Fonte:** slide

$$
\frac{T_1(n)}{T_\infty(n)} = \frac{\Theta(\varphi^n)}{\Theta(n)} = \Theta\!\left(\frac{\varphi^n}{n}\right)
$$

Cresce **esponenzialmente** con $n$ (il numeratore domina il denominatore lineare): per $n = 4$ vale 2,125; per $n = 10$ è già 17,65 ([[algoritmi_paralleli.py]]: $353/20$). Per $P$ molto minore del parallelismo uno scheduler ideale ed efficiente ottiene $T_P \approx T_1/P$ e speedup $\approx P$ ([[lavoro-durata-parallelismo]]); quasi-lineare, **non garantito**.

## Proprietà · [[16 - Algoritmi paralleli.pdf#page=28|p. 28]]

**Un parallelismo elevato non implica un algoritmo efficiente.** Tabella della slide (ipotesi: operazioni aritmetiche a costo costante):

| Algoritmo | Lavoro | Durata |
|---|---|---|
| Fibonacci ricorsivo seriale | $\Theta(\varphi^n)$ | $\Theta(\varphi^n)$ |
| Fibonacci ricorsivo parallelo | $\Theta(\varphi^n)$ | $\Theta(n)$ |
| Fibonacci iterativo seriale | $\Theta(n)$ | $\Theta(n)$ |

Anche con infiniti processori **P-FIB non migliora asintoticamente il tempo della versione iterativa**: la sua durata $\Theta(n)$ è la stessa, ma richiede lavoro esponenziale, cioè con $P$ finito è più lento. P-FIB è un buon *esempio didattico* di parallelismo (alto), non un buon algoritmo. Il parallelismo va **sempre** valutato insieme al lavoro: un buon algoritmo parallelo ha lavoro **dello stesso ordine del miglior algoritmo seriale**.

## Connessioni

- [[fibonacci-ricorsivo]] (versione seriale, base della ricorrenza).
- [[dag-di-calcolo]], [[lavoro-durata-parallelismo]], [[multithreading-dinamico]].
- Confronto con un caso in cui il parallelismo è *efficiente*: [[p-merge-sort]].

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 6 di 10** · ← [[lavoro-durata-parallelismo|Lavoro, durata, speedup e parallelismo]] · [[lezioni|Indice]] · [[merge-sort-parallelo|Merge-Sort′ (Merge Sort parallelo con Merge seriale)]] →
<!-- nav:fine -->
