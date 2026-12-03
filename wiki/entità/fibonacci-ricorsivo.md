---
tipo: entità
categoria: algoritmo
paradigma: "ricorsione ([[iterazione-e-ricorsione]]); non è divide et impera perché i sottoproblemi si sovrappongono"
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=10", "16 - Algoritmi paralleli.pdf#page=11", "16 - Algoritmi paralleli.pdf#page=12", "16 - Algoritmi paralleli.pdf#page=13", "16 - Algoritmi paralleli.pdf#page=28"]
---

# Fibonacci ricorsivo (FIB)

## Problema risolto · [[16 - Algoritmi paralleli.pdf#page=10|p. 10]]

- **Input:** un intero $n \ge 0$.
- **Output:** l'$n$-esimo numero di Fibonacci $F_n$, definito ricorsivamente da

$$
F_0 = 0, \qquad F_1 = 1, \qquad F_i = F_{i-1} + F_{i-2} \quad (i \ge 2)
$$

Esempio: $F_0, F_1, F_2, \dots = 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, \dots$

## Idea

La definizione è già un algoritmo: per calcolare $F_n$ si calcolano $F_{n-1}$ e $F_{n-2}$ con due chiamate ricorsive e si sommano. Il problema è che le due chiamate **non sono indipendenti nel lavoro che fanno**: per esempio `FIB(3)` ricalcola `FIB(2)`, già calcolato da `FIB(4)`.

## Pseudocodice · [[16 - Algoritmi paralleli.pdf#page=10|p. 10]], [[16 - Algoritmi paralleli.pdf#page=11|11]]

> ⚠️ Contraddizione (refuso di impaginazione): nel testo della slide p. 10 le righe dello pseudocodice compaiono in ordine scombinato. L'ordine corretto è quello logico qui sotto, ricostruito dal confronto con la versione parallela di p. 14 (stesse istruzioni, più `spawn` e `sync`).

```
FIB(n)
1  if n ≤ 1
2      return n
3  else x ← FIB(n−1)
4       y ← FIB(n−2)
5       return x+y
```

## Esempio di esecuzione · [[16 - Algoritmi paralleli.pdf#page=12|p. 12]], [[16 - Algoritmi paralleli.pdf#page=13|13]]

![[animazione-fibonacci-ricorsivo.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) su $n = 4$ (istanza mia: la slide mostra l'albero di `FIB(5)`): si vede l'albero delle chiamate crescere in profondità, ogni valore tornare alla madre e il contatore delle chiamate arrivare a 9.

Albero delle chiamate di `FIB(5)` (slide p. 13): ogni nodo interno genera due figli, l'albero ha **profondità $n-1 = 4$** e ripete lo stesso calcolo più volte:

| Sottoproblema | Quante volte compare nell'albero di `FIB(5)` |
|---|---|
| `FIB(5)` | 1 |
| `FIB(4)` | 1 |
| `FIB(3)` | 2 |
| `FIB(2)` | 3 |
| `FIB(1)` | 5 |
| `FIB(0)` | 3 |
| **chiamate totali** | **15** |

(Verificato con [[algoritmi_paralleli.py]]: le chiamate sono 1, 3, 5, 9, 15, 177 per $n = 1, 2, 3, 4, 5, 10$.)

## Correttezza

Per induzione su $n$ ([[correttezza-per-induzione]]): per $n \le 1$ la riga 2 restituisce $n = F_n$; per $n \ge 2$, per **ipotesi induttiva** `FIB(n−1)` $= F_{n-1}$ e `FIB(n−2)` $= F_{n-2}$ (argomenti più piccoli), quindi la riga 5 restituisce $F_{n-1} + F_{n-2} = F_n$. Termina perché l'argomento diminuisce di almeno 1 a ogni chiamata e $n \le 1$ è il caso base.

## Complessità · [[16 - Algoritmi paralleli.pdf#page=11|p. 11]], [[16 - Algoritmi paralleli.pdf#page=12|12]], [[16 - Algoritmi paralleli.pdf#page=13|13]]

Domanda della slide: *che complessità?* — «non banale»: ogni chiamata genera due chiamate ricorsive di dimensione $n-1$ e $n-2$ ed esegue un numero costante di operazioni aggiuntive. Approccio suggerito: albero di ricorsione ([[metodo-albero-di-ricorrenza]]).

### Derivazione — Limite superiore $O(2^n)$ · [[16 - Algoritmi paralleli.pdf#page=13|p. 13]]
**Fonte:** slide (limite superiore $T(n) = O(2^n)$)
**Si parte da:** [[metodo-albero-di-ricorrenza]]: costo = (numero di nodi) × (lavoro costante per nodo)

$$
\begin{aligned}
\text{nodi dell'albero} &\le 1 + 2 + 4 + \dots + 2^{n-1} && \text{profondità } n-1,\ \text{al livello } k \text{ al più } 2^k \text{ nodi} \\
&= 2^n - 1 && \text{somma geometrica} \\
T(n) &\le c\,(2^n - 1) = O(2^n) && c = \text{costo di una chiamata}
\end{aligned}
$$

È un limite **non stretto**: l'albero non è completo, perché il ramo di $n-2$ è più basso del ramo di $n-1$.

### Derivazione — Limite stretto $\Theta(\varphi^n)$ · [[16 - Algoritmi paralleli.pdf#page=13|p. 13]]
**Fonte:** slide (domanda: «il limite stretto? hint: sezione aurea»); soluzione ricostruita da me
> 🧩 Derivazione mia: la slide lascia la domanda aperta con l'indizio della sezione aurea; la lezione seguente dà il risultato $T_1(n) = \Theta(\varphi^n)$ di p. 24 per P-FIB.

**Si parte da:** la ricorrenza del costo. Con $c > 0$ costo costante di una chiamata e $T(0) = T(1) = c$:

$$
T(n) = T(n-1) + T(n-2) + c \qquad (n \ge 2)
$$

Questa **non** è la ricorrenza di Fibonacci per via del $+c$, ma si sistema con uno spostamento:

$$
\begin{aligned}
U(n) &:= T(n) + c && \text{nuova funzione} \\
U(n) &= T(n-1) + T(n-2) + 2c && \text{sostituisco } T(n) = T(n-1)+T(n-2)+c \text{ e sommo } c \\
&= \bigl(T(n-1) + c\bigr) + \bigl(T(n-2) + c\bigr) = U(n-1) + U(n-2) && \text{ricorrenza di Fibonacci!} \\
U(0) &= U(1) = 2c && \text{condizioni iniziali}
\end{aligned}
$$

Una successione che soddisfa la ricorrenza di Fibonacci è una combinazione delle due successioni $\varphi^n$ e $\psi^n$, dove $\varphi, \psi$ sono le radici dell'equazione caratteristica $x^2 = x + 1$:

$$
\varphi = \frac{1 + \sqrt 5}{2} \approx 1{,}618, \qquad \psi = \frac{1 - \sqrt 5}{2} \approx -0{,}618
$$

Con le condizioni iniziali $U(0) = U(1) = 2c$ si ha $U(n) = 2c\,F_{n+1}$ ($F_1 = F_2 = 1$ hanno gli stessi valori iniziali) e per la formula di Binet $F_k = (\varphi^k - \psi^k)/\sqrt 5$:

$$
\begin{aligned}
T(n) &= 2c\,F_{n+1} - c && T = U - c \\
&= \frac{2c}{\sqrt 5}\bigl(\varphi^{n+1} - \psi^{n+1}\bigr) - c && \text{Binet} \\
&= \Theta(\varphi^n) && |\psi| < 1 \Rightarrow \psi^{n+1} \to 0;\ \text{resta il termine in } \varphi^{n+1}
\end{aligned}
$$

**Valori concreti:** per $c = 1$ ($T(0) = T(1) = 1$) $T(n) = 2F_{n+1} - 1$: è il numero di chiamate (3, 5, 9, 15 per $n = 2, \dots, 5$).
**Sanity check:** il rapporto chiamate$/\varphi^n$ tende a $2/(\sqrt 5\,\varphi^{-1}) = 2\varphi/\sqrt 5 \approx 1{,}447$ ([[algoritmi_paralleli.py]]: 1,439 per $n = 10$; 1,447 per $n = 20$ e $30$).
**Ipotesi:** costo costante per chiamata (modello RAM, [[modello-ram]]); aritmetica a costo unitario anche per $F_n$ grande (ipotesi della slide p. 28).

Poiché $\varphi \approx 1{,}618 < 2$, $\Theta(\varphi^n)$ è esponenzialmente più piccolo di $2^n$, ma comunque **esponenziale**: $F_{40}$ richiede già circa $3 \cdot 10^8$ chiamate.

## Proprietà · [[16 - Algoritmi paralleli.pdf#page=28|p. 28]]

- **Lavoro e durata** (serie): lavoro $\Theta(\varphi^n)$ e, perché seriale, durata $\Theta(\varphi^n)$ (tabella di p. 28, → [[p-fib]]).
- **Fibonacci iterativo seriale**: $\Theta(n)$ in lavoro e durata (tabella di p. 28). 🧩 La slide dà solo la riga della tabella; un algoritmo che la realizza tiene le due ultime coppie in variabili:

```
FIB-ITER(n)
1  if n ≤ 1  return n
2  a ← 0;  b ← 1
3  for i ← 2 to n
4      (a, b) ← (b, a+b)
5  return b
```

Il ciclo esegue $n-1$ iterazioni a costo costante: $\Theta(n)$. Calcola ogni $F_i$ **una volta sola**: elimina la ripetizione dei sottoproblemi che rende esponenziale la versione ricorsiva.

## Connessioni

- [[p-fib]]: versione parallela con `spawn` e `sync`.
- [[metodo-albero-di-ricorrenza]], [[equazioni-di-ricorrenza]]: metodo usato per il limite superiore.
- [[iterazione-e-ricorsione]]: la ricorsione non è sempre efficiente.

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 3 di 10** · ← [[multithreading-dinamico|Multithreading dinamico (spawn, sync, parallel)]] · [[lezioni|Indice]] · [[dag-di-calcolo|DAG di calcolo (strand, spawn, sync)]] →
<!-- nav:fine -->
