---
tipo: concetto
importanza_esame: alta
prerequisiti: ["dag-di-calcolo", "notazione-asintotica"]
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=17", "16 - Algoritmi paralleli.pdf#page=19", "16 - Algoritmi paralleli.pdf#page=20", "16 - Algoritmi paralleli.pdf#page=21", "16 - Algoritmi paralleli.pdf#page=22", "16 - Algoritmi paralleli.pdf#page=23", "16 - Algoritmi paralleli.pdf#page=27"]
---

# Lavoro, durata, speedup e parallelismo

## Definizione · [[16 - Algoritmi paralleli.pdf#page=17|p. 17]], [[16 - Algoritmi paralleli.pdf#page=19|19]]

Sia dato un calcolo multithread, cioè un [[dag-di-calcolo]]. L'efficienza si misura con due grandezze **indipendenti dal numero di processori**:

- **Lavoro** $T_1$: il tempo totale per eseguire l'intero calcolo **su un solo processore**, cioè la **somma dei tempi** di tutti gli strand del DAG;
- **Durata** $T_\infty$: il tempo **più lungo** per eseguire gli strand lungo **un qualsiasi cammino** del DAG (il *cammino critico*); è il tempo che servirebbe con processori illimitati.

Se **ogni strand costa un'unità di tempo**: il lavoro è il **numero di vertici** del DAG; la durata è il **numero di vertici del cammino critico**.

Il tempo effettivo di un calcolo dipende anche da quanti processori ci sono e da **come lo scheduler** assegna gli strand ai processori. Con $T_P$ si indica il tempo di esecuzione su $P$ processori; quindi $T_1$ è il lavoro e $T_\infty$ la durata.

> ⚠️ Notazione: queste $T_P$ sono tempi *di un calcolo parallelo*. Non vanno confuse con la $T(n)$ delle ricorrenze: nelle ricorrenze di questa lezione il pedice dice di che misura si parla, per esempio $\mathrm{PM}_1(n)$ (lavoro di P-Merge su $n$ elementi) e $\mathrm{PM}_\infty(n)$ (durata).

## Formule · [[16 - Algoritmi paralleli.pdf#page=19|p. 19]]–[[16 - Algoritmi paralleli.pdf#page=23|23]]

> 🧮 Formula chiave — **legge della durata**: $T_P \ge T_\infty$
> 🧮 Formula chiave — **legge del lavoro**: $T_P \ge T_1 / P$
> 🧮 Formula chiave — **speedup** su $P$ processori: $T_1/T_P \le P$; **parallelismo**: $T_1/T_\infty$

Simboli: $T_P$ = tempo su $P$ processori; $P$ = numero di processori; $T_1$ = lavoro; $T_\infty$ = durata. Ipotesi: modello in cui un processore esegue **un'unità di lavoro per unità di tempo** e ogni strand costa un'unità; lo scheduler non può eseguire uno strand prima che i suoi predecessori siano finiti.

## Derivazioni

### Derivazione — Legge della durata · [[16 - Algoritmi paralleli.pdf#page=19|p. 19]]
**Fonte:** slide, dato come ovvio
**Si parte da:** $T_\infty$ = tempo con un numero illimitato di processori

Un computer con $P$ processori **non può essere più veloce** di uno con processori illimitati: ogni schedulazione su $P$ processori è anche una schedulazione valida con più processori (basta lasciare i processori in più inattivi). Quindi

$$
T_P \;\ge\; T_\infty \qquad \text{(legge della durata)}
$$

Più concretamente: il cammino critico è una catena di strand che **devono** essere eseguiti uno dopo l'altro, qualunque sia il numero di processori; il tempo non scende sotto la sua lunghezza.

### Derivazione — Legge del lavoro · [[16 - Algoritmi paralleli.pdf#page=20|p. 20]]
**Fonte:** slide
**Si parte da:** un'**unità di lavoro** = la quantità di lavoro che un processore esegue in un'unità di tempo

$$
\begin{aligned}
\text{lavoro eseguibile in tempo } T_P \text{ da } P \text{ processori} &= P \cdot T_P && P \text{ unità di lavoro per ogni unità di tempo} \\
P \cdot T_P &\ge T_1 && \text{il lavoro totale da svolgere è } T_1 \\
T_P &\ge \frac{T_1}{P} && \text{divido per } P
\end{aligned}
$$

### Derivazione — Limite dello speedup e speedup lineare · [[16 - Algoritmi paralleli.pdf#page=20|p. 20]], [[16 - Algoritmi paralleli.pdf#page=21|21]]
**Fonte:** slide (la domanda finale di p. 21 è lasciata aperta)
**Si parte da:** lo **speedup** su $P$ processori è $T_1/T_P$, il fattore di riduzione del tempo rispetto a un processore

$$
\begin{aligned}
\frac{T_1}{T_P} &\le \frac{T_1}{T_1/P} && \text{legge del lavoro: } T_P \ge T_1/P \text{ e il denominatore diminuisce} \\
&= P
\end{aligned}
$$

Lo speedup è **al più $P$**. Se è $\Theta(P)$ si ha **speedup lineare**; se è esattamente $P$, **speedup lineare perfetto**.

**Risposta alla domanda di p. 21: «si può avere uno speedup non lineare?»**
- **Sì, sublineare**: se $P$ supera il parallelismo, per la legge della durata $T_P \ge T_\infty$ e quindi lo speedup è al più $T_1/T_\infty$, un valore **fisso** che non cresce più con $P$ (sezione seguente). Anche con $P$ piccolo lo scheduler può non essere perfetto.
- **Superlineare ($> P$)**: **impossibile in questo modello**, per la legge del lavoro. 🧩 Nelle macchine reali capita di osservarlo perché $P$ processori hanno in totale più cache di uno solo, ma allora il confronto non è più a parità di lavoro $T_1$.

### Derivazione — Il parallelismo come limite dello speedup · [[16 - Algoritmi paralleli.pdf#page=22|p. 22]]
**Fonte:** slide
**Si parte da:** parallelismo $= T_1/T_\infty$

$$
\begin{aligned}
\frac{T_1}{T_P} &\le \frac{T_1}{T_\infty} && \text{legge della durata: } T_P \ge T_\infty \\
\end{aligned}
$$

Il **parallelismo** $T_1/T_\infty$ è quindi un **limite superiore allo speedup con un numero qualsiasi di processori**. Tre letture, tutte dalla slide:
1. è il **massimo speedup** ottenibile;
2. è un limite alla possibilità di avere speedup lineare perfetto: quando **$P$ supera il parallelismo** non si può avere speedup perfetto (perché $T_1/T_P \le T_1/T_\infty < P$), e **quanti più processori si usano oltre il parallelismo, tanto meno perfetto è lo speedup**;
3. come rapporto, è la **quantità media di lavoro eseguibile in parallelo in ogni passo lungo il cammino critico**: dividere il lavoro totale per i passi del cammino critico dà quanti strand, in media, si possono eseguire ogni passo.

Esempio · [[16 - Algoritmi paralleli.pdf#page=23|p. 23]]: per [[p-fib]] con $n = 4$, $T_1/T_\infty = 17/8 = 2{,}125$. Non si può ottenere uno speedup molto più che doppio **con nessun numero di processori**; per $n$ maggiori il parallelismo cresce ([[p-fib]]).

### Derivazione — Tempo con uno scheduler goloso · [[16 - Algoritmi paralleli.pdf#page=27|p. 27]]
> 📚 Fonte esterna: Cormen et al., *Introduzione agli algoritmi e strutture dati*, 3ª ed., cap. 27 («Multithreaded algorithms»), teorema sullo scheduler goloso. La slide dice solo che «uno scheduler ideale ed efficiente può ottenere $T_P \approx T_1/P$»; la maggiorazione sotto è il risultato preciso, rielaborato da me (🧩).

Uno scheduler **goloso** a ogni istante esegue **quanti più strand pronti possibile, fino a $P$**. Si dice *passo completo* un istante in cui sono pronti almeno $P$ strand (se ne eseguono $P$) e *passo incompleto* altrimenti (si eseguono tutti i pronti).

$$
\begin{aligned}
\#\text{passi completi} &\le \frac{T_1}{P} && \text{ognuno esegue } P \text{ strand e il totale è } T_1 \\
\#\text{passi incompleti} &\le T_\infty && \text{ogni passo incompleto esegue tutti i pronti: accorcia di 1 il cammino critico residuo} \\
T_P &\le \frac{T_1}{P} + T_\infty && \text{somma}
\end{aligned}
$$

Insieme alle due leggi: $\max(T_\infty, T_1/P) \le T_P \le T_1/P + T_\infty$. Se $P \ll T_1/T_\infty$ (cioè $P$ molto minore del parallelismo), $T_1/P \gg T_\infty$ e quindi $T_P \approx T_1/P$, speedup $\approx P$: il caso citato dalla slide. «**Lo speedup quasi lineare non è garantito**: dipende anche dalla schedulazione e dai costi di parallelizzazione» (slide p. 27: la creazione e la sincronizzazione dei thread costano e qui sono trascurate).

**Sanity check:** per il DAG di [[p-fib]] con $n = 4$ ($T_1 = 17$, $T_\infty = 8$) uno scheduler goloso ([[algoritmi_paralleli.py]]) dà $T_1 = 17$, $T_2 = 10$, $T_3 = 9$, $T_4 = T_8 = 8$: tutti rispettano $\max(8, \lceil 17/P \rceil) \le T_P \le 17/P + 8$ (per esempio $T_2 = 10 \in [9, 16{,}5]$) e lo speedup $17/8 = 2{,}125$ non viene mai superato.

## Spiegazione

Immagina un'officina in cui il lavoro è un grafo di compiti con precedenze. **$T_1$** è il tempo con un solo operaio; **$T_\infty$** il tempo con operai infiniti, limitato dalla catena di compiti incatenati (cammino critico); con $P$ operai non puoi fare meglio né di $T_1/P$ (il lavoro va diviso fra $P$) né di $T_\infty$ (la catena non si accorcia). Il **parallelismo** $T_1/T_\infty$ dice quanti operai al massimo hanno senso: oltre quel numero, gli operai in più restano senza compiti pronti.

Esempio numerico, sempre il DAG di P-FIB(4) ($T_1 = 17$, $T_\infty = 8$):

| $P$ | $T_1/P$ | $T_\infty$ | limite inferiore su $T_P$ | speedup massimo |
|---|---|---|---|---|
| 1 | 17 | 8 | 17 | 1 |
| 2 | 8,5 | 8 | 9 (tempi interi) | 1,89 |
| 4 | 4,25 | 8 | 8 | 2,125 |
| 100 | 0,17 | 8 | 8 | 2,125 |

Oltre $P \approx 2$ o $3$ l'aggiunta di processori non serve: la durata domina.

## Perché importa · [[16 - Algoritmi paralleli.pdf#page=17|p. 17]], [[16 - Algoritmi paralleli.pdf#page=22|22]]

Lavoro e durata permettono di **confrontare algoritmi paralleli senza una macchina**: un algoritmo buono ha **poco lavoro** (non peggiore del miglior algoritmo seriale: altrimenti si spreca) e **molto parallelismo**. La lezione mostra che i due obiettivi possono andare in direzioni opposte → [[p-fib]] (parallelismo enorme, lavoro inutile) e il confronto fra [[merge-sort-parallelo]] e [[p-merge-sort]].

## Connessioni

- [[dag-di-calcolo]]: da lì si leggono $T_1$ e $T_\infty$.
- [[notazione-asintotica]]: nelle analisi ricorsive $T_1(n)$ e $T_\infty(n)$ sono funzioni di $n$ espresse con $\Theta$.
- [[equazioni-di-ricorrenza]]: il lavoro si somma sui sottoproblemi; la durata prende il **massimo** fra i sottoproblemi eseguiti in parallelo.

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 5 di 10** · ← [[dag-di-calcolo|DAG di calcolo (strand, spawn, sync)]] · [[lezioni|Indice]] · [[p-fib|P-FIB (Fibonacci parallelo)]] →
<!-- nav:fine -->
