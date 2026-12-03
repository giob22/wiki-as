---
tipo: concetto
importanza_esame: alta
prerequisiti: ["grafo", "multithreading-dinamico", "ordinamento-topologico"]
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=15", "16 - Algoritmi paralleli.pdf#page=16", "16 - Algoritmi paralleli.pdf#page=17", "16 - Algoritmi paralleli.pdf#page=18"]
---

# DAG di calcolo (strand, spawn, sync)

## Definizione · [[16 - Algoritmi paralleli.pdf#page=15|p. 15]]

Un programma multithread si rappresenta con un **grafo orientato aciclico** (DAG, → [[grafo]]) detto **DAG di calcolo**:
- ogni **vertice** è un'istruzione, o meglio una **sequenza di istruzioni che non contiene alcun controllo parallelo** (`spawn`, `sync`, ritorno da procedura generata): si chiama **strand**;
- ogni **arco** $(u, v)$ è una **dipendenza**: $u$ deve essere eseguito **prima** di $v$.

Come si leggono i vertici e gli archi:
- un vertice con **due successori**: uno dei due è stato generato da un'istruzione `spawn`;
- un vertice con **più predecessori**: i predecessori si **ricongiungono** a causa di un'istruzione `sync`;
- se esiste un **cammino** da $u$ a $v$, i due strand sono **logicamente in serie** (l'ordine è obbligato); altrimenti sono **logicamente in parallelo** (lo scheduler può eseguirli insieme).

## Spiegazione · [[16 - Algoritmi paralleli.pdf#page=16|p. 16]]

Il DAG di [[p-fib]] con $n = 4$ si costruisce dalla sua struttura. Ogni chiamata `P-FIB(n)` con $n \ge 2$ è divisa in **tre strand**, perché le istruzioni `spawn` (riga 3) e `sync` (riga 5) spezzano il corpo:

| Strand | Colore sulla slide | Righe di P-FIB | Cosa fa |
|---|---|---|---|
| primo | nero | 1–3 | test $n \le 1$, `spawn P-FIB(n−1)` |
| secondo | grigio | 4–5 | chiama `P-FIB(n−2)` e arriva al `sync` |
| terzo | bianco | 6 | `return x+y` |

Una chiamata con $n \le 1$ è un **solo strand** (riga 2, `return n`). Gli archi della slide sono di quattro tipi:
- **di generazione** (dal nero alla prima strand della figlia generata, verso il basso) e **di chiamata** (dal grigio alla prima strand della figlia chiamata, verso il basso);
- **di continuazione** (orizzontali: nero → grigio della stessa chiamata);
- **di ritorno** (verso l'alto: dall'ultima strand di ogni figlia al bianco della madre, che attende entrambe).

Nella slide le procedure generate con `spawn` sono in giallo chiaro, quelle chiamate in giallo scuro.

![[16-algoritmi-paralleli-p18-dag-p-fib-4.png]]
*DAG di calcolo di P-FIB(4): in rosso, il cammino critico (slide p. 18).*

### Derivazione — Numero di strand di P-FIB(4) · [[16 - Algoritmi paralleli.pdf#page=16|p. 16]], [[16 - Algoritmi paralleli.pdf#page=18|18]]
**Fonte:** la slide dà il risultato (17) senza conteggio
**Si parte da:** la regola «3 strand per chiamata con $n \ge 2$, 1 strand per chiamata di base»

L'albero delle chiamate di `P-FIB(4)` ha 9 nodi (come in [[fibonacci-ricorsivo]]): 4 chiamate non di base (`P-FIB(4)`, `P-FIB(3)` e due volte `P-FIB(2)`) e 5 chiamate di base (tre `P-FIB(1)` e due `P-FIB(0)`).

$$
\begin{aligned}
\text{strand} &= 3 \cdot (\text{chiamate con } n \ge 2) + 1 \cdot (\text{chiamate di base}) \\
              &= 3 \cdot 4 + 1 \cdot 5 = 17 && \text{coincide con il lavoro } T_1 \text{ della slide}
\end{aligned}
$$

**Sanity check:** [[algoritmi_paralleli.py]] costruisce il DAG strand per strand e conta 17 vertici; per $n = 5, 6, 7$ dà 29, 49, 81.
**Ipotesi:** ogni strand dura **una unità di tempo** (così il lavoro è il numero di vertici).

### Derivazione — Cammino critico di P-FIB(4) · [[16 - Algoritmi paralleli.pdf#page=17|p. 17]], [[16 - Algoritmi paralleli.pdf#page=18|18]]
**Fonte:** la slide dà il risultato (8) e lo disegna in rosso
**Si parte da:** la durata è il numero di strand sul cammino più lungo del DAG

Il cammino rosso della slide attraversa:

$$
\underbrace{\text{nero}_4 \to \text{nero}_3 \to \text{nero}_2}_{\text{discesa lungo gli spawn}} \to \text{grigio}_2 \to \underbrace{\text{base}(0)}_{\text{chiamata }P\text{-FIB}(0)} \to \underbrace{\text{bianco}_2 \to \text{bianco}_3 \to \text{bianco}_4}_{\text{risalita dei ritorni}}
$$

che sono $3 + 1 + 1 + 3 = 8$ strand (pedice = argomento della chiamata). Per sapere che nessun cammino è più lungo si ragiona sulla struttura: sia $D(n)$ il numero di strand del cammino più lungo dentro la chiamata `P-FIB(n)`, dal suo primo all'ultimo strand. Un cammino parte dal nero, poi **o** segue lo spawn dentro `P-FIB(n−1)`, **o** passa per il grigio e segue la chiamata `P-FIB(n−2)`; in entrambi i casi termina nel bianco:

$$
\begin{aligned}
D(0) &= D(1) = 1 && \text{chiamata di base: un solo strand} \\
D(n) &= 1 + \max\{\, D(n-1),\; 1 + D(n-2) \,\} + 1 && \text{nero} + \text{(spawn oppure grigio + chiamata)} + \text{bianco} \\
D(2) &= 1 + \max\{1,\, 1+1\} + 1 = 4 && \\
D(3) &= 1 + \max\{4,\, 1+1\} + 1 = 6 && \\
D(4) &= 1 + \max\{6,\, 1+4\} + 1 = 8 && \text{la durata della slide}
\end{aligned}
$$

**Sanity check:** il codice dà 8 per $n = 4$ e, più in generale, $2n$ per ogni $n \ge 2$ (4, 6, 8, 10, …, 20 per $n = 2, \dots, 10$).

### Come si trova il cammino critico · [[16 - Algoritmi paralleli.pdf#page=17|p. 17]]

Trovare un cammino critico in un DAG richiede tempo $\Theta(V + E)$. 🧩 Perché: si elaborano i vertici in **ordine topologico** ([[ordinamento-topologico]]) e per ogni vertice $v$ si calcola $L(v) = 1 + \max_{(v,w) \in E} L(w)$ (numero di strand del cammino più lungo che parte da $v$); ogni vertice e ogni arco sono visitati una volta, e il massimo di $L$ è la durata.

## Perché importa · [[16 - Algoritmi paralleli.pdf#page=17|p. 17]]

Il DAG rende **misurabile** il parallelismo di un programma senza pensare alla macchina: il numero di vertici dice **quanto lavoro** c'è, la lunghezza del cammino più lungo dice **quanto si può accorciare il tempo al massimo**. Sono i due numeri su cui si basa [[lavoro-durata-parallelismo]].

## Connessioni

- [[multithreading-dinamico]]: `spawn` e `sync` sono ciò che crea biforcazioni e ricongiungimenti nel DAG.
- [[grafo-computazionale]]: anche quello della backpropagation è un DAG, ma i vertici sono operazioni su numeri e gli archi flussi di dati; qui i vertici sono strand e gli archi dipendenze di esecuzione. La slide p. 39 («Derivazione composta») mostra un grafo computazionale fuori contesto in questa lezione.
- [[ordinamento-topologico]]: serve a calcolare il cammino critico.

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 4 di 10** · ← [[fibonacci-ricorsivo|Fibonacci ricorsivo (FIB)]] · [[lezioni|Indice]] · [[lavoro-durata-parallelismo|Lavoro, durata, speedup e parallelismo]] →
<!-- nav:fine -->
