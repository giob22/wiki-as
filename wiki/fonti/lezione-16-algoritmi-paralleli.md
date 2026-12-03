---
tipo: fonte
titolo: "Algoritmi paralleli"
file_raw: "16 - Algoritmi paralleli.pdf"
pagine: "1-39"
data_ingest: 2026-12-03
formato: slide-pdf
argomenti: [algoritmi paralleli, multithreading dinamico, spawn, sync, DAG di calcolo, lavoro, durata, speedup, parallelismo, P-FIB, Merge Sort parallelo, P-Merge]
---

# Lezione 16 — Algoritmi paralleli (16 - Algoritmi paralleli.pdf)

## Sommario · [[16 - Algoritmi paralleli.pdf#page=1|p. 1]]–[[16 - Algoritmi paralleli.pdf#page=4|4]]

Slide del Prof. Marrone sugli **algoritmi paralleli** per macchine a memoria condivisa. Dopo aver distinto i modelli di programmazione (threading statico con C++11, multithreading dinamico con OpenMP), la lezione adotta il **multithreading dinamico**, in cui `spawn` e `sync` aggiungono parallelismo allo pseudocodice senza cambiare il risultato. Un programma multithread si rappresenta con un **DAG di calcolo**; la sua efficienza si misura con **lavoro** $T_1$, **durata** $T_\infty$, **speedup** e **parallelismo** $T_1/T_\infty$, con le leggi $T_P \ge T_\infty$ e $T_P \ge T_1/P$. Il primo esempio è Fibonacci (seriale, $\Theta(\varphi^n)$, e parallelo P-FIB: parallelismo alto ma lavoro inutile). Il secondo è il Merge Sort: la versione con solo le chiamate ricorsive parallele ha parallelismo $\Theta(\lg n)$; rendendo parallela anche la fusione (**P-Merge**, con ricerca binaria della mediana) il parallelismo di **P-Merge-Sort** sale a $\Theta(n/\lg^2 n)$ con lo stesso lavoro $\Theta(n \lg n)$.

## Percorso della lezione

Pagine del wiki nell'ordine di prima comparsa nelle slide:
1. [[multithreading-dinamico]] — pp. 2–9, 14: algoritmi seriali e paralleli, threading statico e dinamico, `spawn`/`sync`
2. [[fibonacci-ricorsivo]] — pp. 10–13: numeri di Fibonacci e costo $\Theta(\varphi^n)$
3. [[dag-di-calcolo]] — pp. 15–18: strand, archi, DAG di P-FIB(4), cammino critico
4. [[lavoro-durata-parallelismo]] — pp. 17, 19–23: lavoro, durata, speedup, parallelismo
5. [[p-fib]] — pp. 14, 24–28: P-FIB, lavoro, durata, parallelismo, tabella «parallelismo ≠ efficienza»
6. [[merge-sort-parallelo]] — p. 29: Merge-Sort′
7. [[p-merge]] — pp. 30–32, 34–36: fusione parallela e sua analisi
8. [[ricerca-binaria]] — p. 33: Binary-Search
9. [[p-merge-sort]] — pp. 37–38: P-Merge-Sort e confronto

Già lette, riprese in questa lezione: *merge-sort* e *merge* (lezione 06), *equazioni-di-ricorrenza*, *teorema-dell-esperto*, *metodo-di-sostituzione* (lezioni 03–06), *grafo-computazionale* e *ordinamento-topologico* (DAG, lezioni 13–14).

**Ordine consigliato.** Le slide spezzano P-FIB in due punti (pseudocodice a p. 14, analisi a pp. 24–28) e la ricerca binaria è usata a p. 31 prima di essere mostrata a p. 33. Qui conviene leggere il pacchetto «concetti» ([[multithreading-dinamico]], [[dag-di-calcolo]], [[lavoro-durata-parallelismo]]), poi gli algoritmi nell'ordine dell'indice; prima del pseudocodice di [[p-merge]] può essere utile dare uno sguardo a [[ricerca-binaria]].

## Punti chiave · [[16 - Algoritmi paralleli.pdf#page=2|p. 2]]–[[16 - Algoritmi paralleli.pdf#page=4|4]], [[16 - Algoritmi paralleli.pdf#page=9|9]], [[16 - Algoritmi paralleli.pdf#page=14|14]]

1. Gli algoritmi visti finora sono seriali; per sfruttare processori multipli si divide l'elaborazione fra più thread (memoria condivisa).
2. Nel **multithreading dinamico** il programmatore indica solo le operazioni parallelizzabili; il runtime bilancia il carico. Togliendo i costrutti di parallelizzazione si ottiene un programma seriale funzionante.
3. `spawn` genera una procedura figlia e la madre continua; `sync` aspetta tutte le figlie. Lo scheduler decide cosa va davvero in parallelo.
4. Il **DAG di calcolo** ha per vertici gli *strand* e per archi le dipendenze.
5. **Lavoro** $T_1$ = vertici; **durata** $T_\infty$ = cammino critico; leggi $T_P \ge T_\infty$ e $T_P \ge T_1/P$; speedup $\le P$; parallelismo $T_1/T_\infty$ limita lo speedup.
6. P-FIB: $T_1 = \Theta(\varphi^n)$, $T_\infty = \Theta(n)$, parallelismo $\Theta(\varphi^n/n)$; ma il Fibonacci iterativo ha già $\Theta(n)$: **parallelismo alto ≠ algoritmo efficiente**.
7. Merge-Sort′: lavoro $\Theta(n\lg n)$, durata $\Theta(n)$, parallelismo $\Theta(\lg n)$. P-Merge: lavoro $\Theta(n)$, durata $\Theta(\lg^2 n)$. P-Merge-Sort: lavoro $\Theta(n\lg n)$, durata $\Theta(\lg^3 n)$, parallelismo $\Theta(n/\lg^2 n)$.

## Refusi e note · [[16 - Algoritmi paralleli.pdf#page=5|p. 5]], [[16 - Algoritmi paralleli.pdf#page=10|10]], [[16 - Algoritmi paralleli.pdf#page=29|29]], [[16 - Algoritmi paralleli.pdf#page=35|35]], [[16 - Algoritmi paralleli.pdf#page=39|39]]

- pp. 5–6, 7–8, 10–11, 20–21: slide duplicate (la seconda aggiunge una domanda o niente: p. 11 «Che complessità?», p. 21 «Si può avere uno speedup non lineare?» → risposte in [[lavoro-durata-parallelismo]]).
- p. 10: nel testo estratto le righe di FIB sono in ordine scombinato; ordine ricostruito in [[fibonacci-ricorsivo]] (⚠️).
- p. 29: nel testo le chiamate ricorsive di Merge-Sort′ compaiono senza apice (⚠️ in [[merge-sort-parallelo]]).
- p. 35: la slide scrive $PM_\infty(n) = PM_\infty(3n/4) + \Theta(\lg n)$ con l'uguale; è una maggiorazione (caso peggiore, derivazione in [[p-merge]]).
- pp. 35, 38: «si può dimostrare» $\Theta(\lg^2 n)$ e $\Theta(\lg^3 n)$: la dimostrazione di $O$ è ricostruita nelle pagine; per $\Omega(\lg^2 n)$ resta un ❓ in [[p-merge]].
- p. 39: «Derivazione composta» è un grafo computazionale **fuori contesto** in questa lezione (richiama la [[grafo-computazionale|lezione 14]]), senza testo: probabilmente slide rimasta da un'altra presentazione.

## Concetti introdotti

[[multithreading-dinamico]], [[dag-di-calcolo]], [[lavoro-durata-parallelismo]], [[fibonacci-ricorsivo]], [[p-fib]], [[merge-sort-parallelo]], [[p-merge]], [[ricerca-binaria]], [[p-merge-sort]].

## Domande aperte

- Le slide non dicono come lo scheduler assegna davvero gli strand (si cita solo uno scheduler «ideale»): il teorema dello scheduler goloso è riportato come 📚 fonte esterna in [[lavoro-durata-parallelismo]].
- La slide p. 28 assume operazioni aritmetiche a costo costante anche per $F_n$ grande; nella realtà $F_n$ ha $\Theta(n)$ bit.
- Condizioni di *data race* e sincronizzazione sulle variabili condivise non sono trattate (solo accennate in [[multithreading-dinamico]] 🧩).

## Domande da esame

- Che cosa distingue threading statico e multithreading dinamico? Che cosa fanno `spawn` e `sync`? Perché togliendoli si ottiene un programma seriale corretto?
- Definire DAG di calcolo, strand, lavoro, durata. Come si trova il cammino critico e con quale costo?
- Enunciare e dimostrare la legge del lavoro e la legge della durata. Perché lo speedup è al più $P$? Si può avere speedup superlineare?
- Che cosa dice il parallelismo $T_1/T_\infty$ e perché limita lo speedup?
- Calcolare lavoro, durata e parallelismo di P-FIB(4) dal DAG. Ricavare $T_1(n) = \Theta(\varphi^n)$ e $T_\infty(n) = \Theta(n)$.
- Perché P-FIB ha molto parallelismo ma non è un buon algoritmo? Confrontarlo con il Fibonacci iterativo.
- Analizzare Merge-Sort′: lavoro, durata, parallelismo. Dov'è il collo di bottiglia?
- Spiegare P-Merge: scelta della mediana, ricerca binaria, calcolo di $q_3$, due sottoproblemi indipendenti. Perché si suppone $n_1 \ge n_2$? Perché ogni chiamata ha al più $3n/4$ elementi?
- Ricavare $PM_\infty(n) = \Theta(\lg^2 n)$ (almeno il limite superiore) e $PM_1(n) = \Theta(n)$ per sostituzione.
- Ricavare la durata $\Theta(\lg^3 n)$ e il parallelismo di P-Merge-Sort; confrontare con Merge-Sort′.

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 1 di 10** · ← [[generazione-di-permutazioni|Generazione di tutte le permutazioni]] · [[lezioni|Indice]] · [[multithreading-dinamico|Multithreading dinamico (spawn, sync, parallel)]] →
<!-- nav:fine -->
