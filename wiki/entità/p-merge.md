---
tipo: entità
categoria: algoritmo
paradigma: "[[divide-et-impera]] + [[multithreading-dinamico]]"
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=30", "16 - Algoritmi paralleli.pdf#page=31", "16 - Algoritmi paralleli.pdf#page=32", "16 - Algoritmi paralleli.pdf#page=34", "16 - Algoritmi paralleli.pdf#page=35", "16 - Algoritmi paralleli.pdf#page=36"]
---

# P-Merge (fusione parallela)

## Problema risolto · [[16 - Algoritmi paralleli.pdf#page=30|p. 30]]

Per aumentare il parallelismo di [[merge-sort-parallelo]] si rende **multithread anche la fusione**. Si hanno due sottoarray ordinati

- $T[p_1..r_1]$ di lunghezza $n_1 = r_1 - p_1 + 1$,
- $T[p_2..r_2]$ di lunghezza $n_2 = r_2 - p_2 + 1$,

da fondere in un sottoarray $A[p_3..r_3]$ di lunghezza $r_3 - p_3 + 1 = n_1 + n_2$. Si **suppone $n_1 \ge n_2$** (altrimenti si scambiano i ruoli). Rispetto a [[merge]], P-Merge:
- **non richiede che i due sottoarray siano adiacenti**;
- inserisce gli elementi fusi in un **vettore passato come parametro** ($A$), senza sovrascrivere $T$.

## Idea · [[16 - Algoritmi paralleli.pdf#page=31|p. 31]], [[16 - Algoritmi paralleli.pdf#page=32|32]]

Divide et impera sul **valore**, non sulla posizione:

1. si prende la **mediana** del sottoarray più lungo: $x = T[q_1]$ con $q_1 = \lfloor (p_1 + r_1)/2 \rfloor$;
2. con la [[ricerca-binaria]] si trova nel sottoarray più corto l'indice $q_2$ del **primo elemento $\ge x$**: quindi $T[p_2..q_2-1] < x$ e $T[q_2..r_2] \ge x$;
3. la **posizione finale** di $x$ in $A$ è nota: davanti a $x$ ci sono gli elementi $< x$ (o $\le x$) di entrambi i sottoarray, cioè $(q_1 - p_1) + (q_2 - p_2)$, quindi
$$ q_3 = p_3 + (q_1 - p_1) + (q_2 - p_2), \qquad A[q_3] \leftarrow x $$
4. restano **due sottoproblemi indipendenti**, uno per i valori piccoli e uno per i grandi:
   - fondere $T[p_1..q_1-1]$ con $T[p_2..q_2-1]$ in $A[p_3..q_3-1]$;
   - fondere $T[q_1+1..r_1]$ con $T[q_2..r_2]$ in $A[q_3+1..r_3]$;
   e li si esegue **in parallelo** (uno con `spawn`, l'altro con una chiamata).

![[16-algoritmi-paralleli-p31-p-merge-schema.png]]
*Schema di P-Merge: $T[p_1..r_1]$ diviso in $q_1 - p_1$ elementi prima di $x$, $T[p_2..r_2]$ diviso in $q_2 - p_2$ elementi $< x$ e il resto $\ge x$; $x$ in $A[q_3]$ (slide p. 31).*

**Caso base** · [[16 - Algoritmi paralleli.pdf#page=32|p. 32]]: entrambi i sottoarray vuoti: non c'è nulla da fare. Occorre gestire bene il sottoarray vuoto ($T[p_2..r_2]$ quando $n_1 \ge n_2$ e $n_2 = 0$: la ricerca binaria restituisce $p_2$ e i due sottoproblemi si riducono a un solo sottoarray). Ad ogni passo la dimensione complessiva dei sottoproblemi **diminuisce di una unità** (l'elemento $x$ è stato collocato): la ricorsione termina.

## Pseudocodice · [[16 - Algoritmi paralleli.pdf#page=34|p. 34]]

```
P-Merge(T, p1, r1, p2, r2, A, p3)
1   n1 ← r1−p1+1
2   n2 ← r2−p2+1
3   if n1 < n2                 ▷ assicura che n1 ≥ n2
4       scambia p1 con p2
5       scambia r1 con r2
6       scambia n1 con n2
7   if n1 = 0                  ▷ entrambi vuoti?
8       return
9   else q1 ← ⌊(p1+r1)/2⌋
10      q2 ← Binary-Search(T[q1], T, p2, r2)
11      q3 ← p3+(q1−p1)+(q2−p2)
12      A[q3] ← T[q1]
13      spawn P-Merge(T, p1, q1−1, p2, q2−1, A, p3)
14      P-Merge(T, q1+1, r1, q2, r2, A, q3+1)
15      sync
```

(La numerazione delle righe è mia; la slide non numera.)

## Esempio di esecuzione · [[16 - Algoritmi paralleli.pdf#page=30|p. 30]], [[16 - Algoritmi paralleli.pdf#page=31|31]], [[16 - Algoritmi paralleli.pdf#page=34|34]]

![[animazione-p-merge.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) con istanza mia (la slide mostra solo lo schema): $T[1..7] = \langle 2, 5, 8, 11, 14, 17, 20 \rangle$ e $T[8..10] = \langle 4, 9, 15 \rangle$, $n_1 = 7$, $n_2 = 3$. Ogni fotogramma mostra la mediana $x$, l'indice $q_2$ trovato dalla ricerca binaria, la posizione $q_3$ e l'array $A$ che si riempie; le due fusioni rimaste sono indipendenti.

Prima chiamata: $q_1 = \lfloor (1+7)/2 \rfloor = 4$, $x = T[4] = 11$; la ricerca binaria in $T[8..10] = \langle 4, 9, 15 \rangle$ dà $q_2 = 10$ (primo elemento $\ge 11$ è $15$); $q_3 = 1 + (4 - 1) + (10 - 8) = 6$, quindi $A[6] = 11$. Davanti a 11 ci sono $3 + 2 = 5$ elementi ($2, 5, 8$ da $T_1$; $4, 9$ da $T_2$): coerente con $q_3 = 6$. Si ottiene infine $A = \langle 2, 4, 5, 8, 9, 11, 14, 15, 17, 20 \rangle$ (verificato in [[algoritmi_paralleli.py]]).

## Correttezza

Per induzione sulla dimensione totale $n = n_1 + n_2$ dei due sottoarray:
- **Base** ($n = 0$): non c'è niente da collocare, $A[p_3..r_3]$ è vuoto.
- **Passo:** $x$ è la mediana di $T[p_1..r_1]$, $q_2$ il primo indice con $T[q_2] \ge x$ in $T[p_2..r_2]$ (ordinato). Gli elementi **minori di $x$** sono esattamente $T[p_1..q_1-1]$ e $T[p_2..q_2-1]$ (per l'ordinamento dei due sottoarray); quelli **maggiori o uguali** sono $T[q_1+1..r_1]$ e $T[q_2..r_2]$. Nell'output ordinato $x$ viene dopo tutti i primi — che sono $(q_1 - p_1) + (q_2 - p_2)$ — e prima di tutti gli altri: la sua posizione è $q_3$. I due sottoproblemi hanno dimensione totale $< n$ e scrivono in zone **disgiunte** di $A$ ($A[p_3..q_3-1]$ e $A[q_3+1..r_3]$), quindi per ipotesi induttiva le riempiono correttamente e possono andare in parallelo.

## Complessità · [[16 - Algoritmi paralleli.pdf#page=35|p. 35]], [[16 - Algoritmi paralleli.pdf#page=36|36]]

### Derivazione — Durata $\mathrm{PM}_\infty(n) = \Theta(\lg^2 n)$ · [[16 - Algoritmi paralleli.pdf#page=35|p. 35]]
**Fonte:** slide (risultato: ricorrenza e soluzione date, soluzione non dimostrata)
**Si parte da:** [[lavoro-durata-parallelismo]]: le due chiamate (`spawn` e chiamata) sono in parallelo, quindi conta **la più costosa**; $\mathrm{PM}_\infty(n)$ è la durata per fondere $n = n_1 + n_2$ elementi

**Passo 1 — la chiamata più grande ha al più $3n/4$ elementi.** Poiché $n_1 \ge n_2$:

$$
\begin{aligned}
n_2 &= \frac{n_2 + n_2}{2} \le \frac{n_1 + n_2}{2} = \frac n2 && n_2 \le n_1 \\
\lfloor n_1/2 \rfloor + n_2 &\le \frac{n_1}{2} + \frac{n_2}{2} + \frac{n_2}{2} && \lfloor n_1/2\rfloor \le n_1/2;\ n_2 = n_2/2 + n_2/2 \\
&\le \frac{n_1 + n_2}{2} + \frac n4 && \text{primi due termini} = n/2;\ n_2/2 \le n/4 \\
&= \frac{3n}{4}
\end{aligned}
$$

Nel caso peggiore una chiamata fonde $\lfloor n_1/2 \rfloor + n_2$ elementi (tutta la parte di $T_2$ finisce da una parte della mediana): al più $3n/4$. L'altra chiamata fonde meno. Il costo di una chiamata, escluse le ricorsive, è la ricerca binaria $\Theta(\lg n)$ (più $\Theta(1)$): quindi

$$
\mathrm{PM}_\infty(n) \;\le\; \mathrm{PM}_\infty(3n/4) + \Theta(\lg n)
$$

La slide la scrive con l'uguale, nel caso peggiore. **Il teorema dell'esperto non si applica**: la ricorrenza ha un solo sottoproblema ($a = 1$) di dimensione $\tfrac34 n$ ($b = 4/3$), $n^{\log_b a} = n^0 = 1$ e $f(n) = \lg n$ non è confrontabile polinomialmente con 1 ([[teorema-dell-esperto]]).

**Passo 2 — soluzione per sostituzione (limite superiore).** Si ipotizza $\mathrm{PM}_\infty(n) \le a \lg^2 n$ per qualche $a > 0$ e $n \ge n_0$ ([[metodo-di-sostituzione]]). Posto $\beta = \lg(4/3) \approx 0{,}415$ (quindi $\lg(3n/4) = \lg n - \beta$) e $f(n) \le c \lg n$:

$$
\begin{aligned}
\mathrm{PM}_\infty(n) &\le a \lg^2(3n/4) + c \lg n && \text{ipotesi induttiva su } 3n/4 \\
&= a(\lg n - \beta)^2 + c \lg n && \lg(3n/4) = \lg n - \beta \\
&= a \lg^2 n - (2 a \beta - c) \lg n + a \beta^2 && \text{sviluppo il quadrato} \\
&\le a \lg^2 n && \text{se } (2a\beta - c)\lg n \ge a\beta^2
\end{aligned}
$$

L'ultima condizione vale per $a \ge c/\beta$ (allora $2a\beta - c \ge a\beta$) e $\lg n \ge \beta$, cioè per ogni $n \ge 2$ (dato che $\beta < 1$): con $a$ abbastanza grande da coprire i casi base. Quindi $\mathrm{PM}_\infty(n) = O(\lg^2 n)$.

**Passo 3 — perché $\lg^2 n$ è anche il limite inferiore.** Intuizione: la ricorrenza $\mathrm{PM}_\infty(n) = \mathrm{PM}_\infty(3n/4) + \Theta(\lg n)$ si espande in $\log_{4/3} n = \Theta(\lg n)$ livelli, ognuno con costo $\Theta(\lg(\text{dimensione}))$ e le dimensioni restano $\ge 1$: la somma $\sum_{k=0}^{\Theta(\lg n)} \lg\bigl((3/4)^k n\bigr)$ è $\Theta(\lg^2 n)$.

> ❓ Salto non ricostruito: la slide afferma $\Theta(\lg^2 n)$ senza dimostrare $\Omega(\lg^2 n)$; la somma sopra vale se *esiste* un input su cui la ricorsione scende davvero di un fattore $3/4$ (o comunque costante) a ogni livello, cosa che non ho verificato per tutti i livelli. Anche gli input casuali del codice ([[algoritmi_paralleli.py]]) danno durate **molto inferiori** a $\lg^2 n$ (per $n = 4096$: 90 contro $\lg^2 n = 144$) perché non sono il caso peggiore. Il limite superiore è dimostrato; l'uguaglianza $\Theta$ è quella della slide.

### Derivazione — Lavoro $\mathrm{PM}_1(n) = \Theta(n)$ · [[16 - Algoritmi paralleli.pdf#page=36|p. 36]]
**Fonte:** slide (risultato dato; «con il metodo di sostituzione si può dimostrare»)
**Si parte da:** il lavoro **somma** tutti i costi

**Limite inferiore.** $\mathrm{PM}_1(n) = \Omega(n)$ perché bisogna **copiare $n$ elementi da $T$ ad $A$**: ciascuno va scritto almeno una volta.

**Limite superiore.** Nel caso peggiore le due invocazioni ricorsive fondono al più $n - 1$ elementi in totale (l'elemento $x$ è già collocato). Se una fonde $\alpha n$ elementi, l'altra ne fonde al più $(1-\alpha)n$, con $\tfrac14 \le \alpha \le \tfrac34$. Perché: $n_1/2 \ge n/4$ elementi di $T_1$ stanno da una parte della mediana e altrettanti dall'altra, mentre tutto $T_2$ può finire da una sola parte (Passo 1: al più $3n/4$ in totale). Quindi ciascuna delle due chiamate ha **almeno $\approx n/4$** e **al più $3n/4$** elementi (arrotondamenti trascurati come nella slide).

$$
\mathrm{PM}_1(n) \le \mathrm{PM}_1(\alpha n) + \mathrm{PM}_1((1-\alpha)n) + c \lg n, \qquad \tfrac14 \le \alpha \le \tfrac34
$$

dove $\alpha$ può **cambiare a ogni livello** di ricorsione. Con la [[metodo-di-sostituzione|sostituzione]] si dimostra $\mathrm{PM}_1(n) \le c_1 n - c_2 \lg n$ (la sottrazione di $c_2 \lg n$ serve a far tornare i conti nel passo induttivo):

$$
\begin{aligned}
\mathrm{PM}_1(n) &\le c_1 \alpha n - c_2 \lg(\alpha n) + c_1 (1-\alpha) n - c_2 \lg\bigl((1-\alpha) n\bigr) + c \lg n && \text{ipotesi induttiva sui due sottoproblemi} \\
&= c_1 n - c_2\bigl(\lg \alpha + \lg(1-\alpha) + 2\lg n\bigr) + c \lg n && \alpha n + (1-\alpha) n = n \\
&= c_1 n - c_2 \lg n - \bigl(c_2 (\lg n + \lg(\alpha(1-\alpha))) - c \lg n\bigr) && \text{isolo } -c_2 \lg n \\
&\le c_1 n - c_2 \lg n && \text{se } c_2(\lg n + \lg(\alpha(1-\alpha))) \ge c \lg n
\end{aligned}
$$

Con $\tfrac14 \le \alpha \le \tfrac34$ si ha $\alpha(1-\alpha) \ge \tfrac{3}{16}$, quindi $\lg(\alpha(1-\alpha)) \ge \lg(3/16) \approx -2{,}415$. Scegliendo $c_2 = 2c$ la condizione diventa $2c(\lg n - 2{,}415) \ge c \lg n$, cioè $\lg n \ge 4{,}83$, vera per $n \ge 29$. Il $c_1$ si sceglie abbastanza grande da coprire i casi base. Perciò $\mathrm{PM}_1(n) = O(n)$ e, con il limite inferiore, $\mathrm{PM}_1(n) = \Theta(n)$.

**Sanity check:** [[algoritmi_paralleli.py]] conta il lavoro (passi di ricerca binaria + scritture) su input casuali: $\mathrm{PM}_1(n)/n$ = 2,00; 2,12; 2,06; 2,12; 2,14; 2,12 per $n = 8, 16, 64, 256, 1024, 4096$ — costante, come $\Theta(n)$.
**Ipotesi:** si trascurano gli arrotondamenti ($\lfloor\cdot\rfloor$) come fa la slide.

### Parallelismo di P-Merge · [[16 - Algoritmi paralleli.pdf#page=36|p. 36]]
$$
\frac{\mathrm{PM}_1(n)}{\mathrm{PM}_\infty(n)} = \frac{\Theta(n)}{\Theta(\lg^2 n)} = \Theta\!\left(\frac{n}{\lg^2 n}\right)
$$
Molto più alto del $\Theta(1)$ di un `Merge` seriale (lavoro $n$, durata $n$).

## Proprietà

Il lavoro di P-Merge è lineare come quello di [[merge]] (**nessuna perdita di efficienza**), ma la durata scende da $\Theta(n)$ a $\Theta(\lg^2 n)$. La fusione non è in-place: scrive in $A$ distinto da $T$.

## Connessioni

- [[ricerca-binaria]]: trova $q_2$ in $\Theta(\lg n)$.
- [[merge]]: versione seriale; [[p-merge-sort]]: P-Merge usato dentro Merge Sort.
- [[teorema-dell-esperto]]: non applicabile qui; [[metodo-di-sostituzione]]: usato per i due risultati.

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 8 di 10** · ← [[merge-sort-parallelo|Merge-Sort′ (Merge Sort parallelo con Merge seriale)]] · [[lezioni|Indice]] · [[ricerca-binaria|Ricerca binaria (Binary-Search, versione di P-Merge)]] →
<!-- nav:fine -->
