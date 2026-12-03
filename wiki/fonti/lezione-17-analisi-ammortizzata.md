---
tipo: fonte
titolo: "Analisi ammortizzata"
file_raw: "17 - Analisi ammortizzata.pdf"
pagine: "1-55"
data_ingest: 2026-12-03
formato: slide-pdf
argomenti: [analisi ammortizzata, aggregazione, accantonamento, potenziale, pila con multipop, contatore binario, splay tree]
---

# Lezione 17 — Analisi ammortizzata (17 - Analisi ammortizzata.pdf)

## Sommario · [[17 - Analisi ammortizzata.pdf#page=1|p. 1]]–[[17 - Analisi ammortizzata.pdf#page=5|5]]

Slide del Prof. Marrone sull'**analisi ammortizzata**: si studia il costo di un'intera **sequenza** di operazioni, non il caso peggiore di ciascuna operazione presa da sola. È un limite **deterministico** sulla somma dei costi (diverso dal caso medio, che è probabilistico). Tre metodi — **aggregazione**, **accantonamento**, **potenziale** — cambiano gli strumenti della dimostrazione, non i costi reali; applicati a una **pila con Multi-Pop** e a un **contatore binario** danno tutti $O(1)$ ammortizzato. Il potenziale si applica poi agli **splay tree** (alberi auto-aggiustanti della lezione 12): con $\Phi = \sum \log_2 d(x)$ e il *lemma di accesso* (zig $\le 1 + 3\Delta r$, zig-zig e zig-zag $\le 3\Delta r$) si ottiene $O(\log n)$ ammortizzato per ricerca, inserimento ed eliminazione. Una appendice dà le dimostrazioni formali.

> ⚠️ Nota sulla notazione: le slide usano $T(n)$ per il costo totale di una *sequenza* di $n$ operazioni (e $C$ per una costante, due volte con significati diversi). Il docente stesso ha osservato che è fonte di confusione con il $T(n)$ dei tempi di esecuzione. Nel wiki si usa $S(n)$ per il costo totale reale della sequenza, $\hat c$ per il costo ammortizzato, $K$ per la costante (dettagli in [[analisi-ammortizzata]]).

## Percorso della lezione

Pagine del wiki nell'ordine di prima comparsa nelle slide:
1. [[analisi-ammortizzata]] — pp. 2–5: perché, cosa garantisce, tre metodi
2. [[metodo-dell-aggregazione]] — pp. 6–10, 13–16: metodo e due esempi
3. [[pila-con-multipop]] — pp. 7–10, 18–20, 23, 26: la struttura e i suoi conti
4. [[contatore-binario]] — pp. 11–16, 21, 27, 47: Increment
5. [[metodo-dell-accantonamento]] — pp. 17–21
6. [[metodo-del-potenziale]] — pp. 22–28, 47
7. [[analisi-ammortizzata-degli-splay-tree]] — pp. 29–44, 48–55: splay, potenziale, lemma di accesso, dimostrazioni

Già lette, riprese in questa lezione: *splay-tree*, *splay*, *splay-tree-operazioni* (lezione 12), *pila* (lezione 04), *casi-di-complessita* (lezione 03).

**Ordine consigliato.** Le slide presentano una struttura alla volta; nel wiki conviene leggere prima [[analisi-ammortizzata]], poi [[pila-con-multipop]] e [[contatore-binario]] (le strutture), poi i tre metodi in ordine, ciascuno con i due esempi, e infine gli splay tree.

## Punti chiave · [[17 - Analisi ammortizzata.pdf#page=2|p. 2]], [[17 - Analisi ammortizzata.pdf#page=4|4]]–[[17 - Analisi ammortizzata.pdf#page=6|6]], [[17 - Analisi ammortizzata.pdf#page=17|17]], [[17 - Analisi ammortizzata.pdf#page=22|22]], [[17 - Analisi ammortizzata.pdf#page=28|28]]

1. Una singola operazione può essere molto costosa, ma se modifica lo stato lo stesso costo può non ripetersi: si studia la **sequenza**.
2. Ammortizzato **≠ caso medio**: è un limite deterministico sulla somma, non una media probabilistica.
3. Aggregazione = contare il costo totale della sequenza; accantonamento = tariffe con credito mai negativo; potenziale = credito come funzione dello stato, $\hat c_i = c_i + \Phi(D_i) - \Phi(D_{i-1})$ con somma telescopica.
4. Pila con Multi-Pop: $p + r \le 2p \le 2n$; contatore: il bit $j$ cambia $\lfloor n/2^j\rfloor$ volte, totale $< 2n$.
5. Splay tree: $\Phi = \sum r(x)$, $r(x) = \log_2 d(x)$; passo zig $\le 1 + 3\Delta r$, zig-zig/zig-zag $\le 3\Delta r$; somma telescopica ⇒ $\hat c_{\text{splay}} \le 1 + 3(\log_2 n - r_0(x)) = O(\log n)$.
6. Una singola operazione di uno splay tree può costare $\Theta(n)$: il vincolo è sul costo totale della sequenza.

## Refusi e note · [[17 - Analisi ammortizzata.pdf#page=2|p. 2]], [[17 - Analisi ammortizzata.pdf#page=3|3]], [[17 - Analisi ammortizzata.pdf#page=12|12]], [[17 - Analisi ammortizzata.pdf#page=22|22]], [[17 - Analisi ammortizzata.pdf#page=40|40]], [[17 - Analisi ammortizzata.pdf#page=43|43]], [[17 - Analisi ammortizzata.pdf#page=44|44]]

- p. 2: nel testo «non il caso peggiore di peggiore di ogni operazione» e «operazioni operazioni ammissibili» (ripetizioni nel testo estratto).
- pp. 4 e 10: $T(n)$ e $C$: vedi la nota sulla notazione sopra.
- p. 3: il valore 2,2 è «solo un esempio»: l'analisi deve dimostrare un limite per ogni sequenza.
- p. 12 e p. 14: le figure del contatore usano indici da 0 e rappresentazione con bit meno significativo a destra; la colonna *Flip* è il costo della singola operazione, non cumulativo.
- pp. 38 e 39: la slide p. 38 dice «una foglia ha dimensione 1, quindi rango zero» ($\log_2 1 = 0$).
- p. 40: le cifre 6,907 e 5,322 coincidono con quelle ricalcolate nel wiki ([[analisi_ammortizzata.py]]).
- p. 44: la tabella dà per i BST «costo ammortizzato $O(n)$» (limite del caso peggiore); AVL e rosso-neri sono $O(\log n)$ anche nel caso peggiore, splay solo ammortizzato.
- ⚠️ La variante di `DELETE` di p. 36 (splay del nodo, poi join) differisce da quella della lezione 12 (Tree-Delete, poi splay del padre): vedi [[analisi-ammortizzata-degli-splay-tree]].
- Le numerazioni delle slide a partire da p. 47 (stampate) sono sfalsate di 1 rispetto al contatore del PDF (la p. 47 del PDF porta il numero 46); qui si cita sempre il numero del PDF.

## Concetti introdotti

[[analisi-ammortizzata]], [[metodo-dell-aggregazione]], [[metodo-dell-accantonamento]], [[metodo-del-potenziale]], [[analisi-ammortizzata-degli-splay-tree]], [[pila-con-multipop]], [[contatore-binario]].

## Domande aperte

- Le slide non danno lo pseudocodice di `MULTIPOP` (aggiunto dal Cormen, marcato 📚 in [[pila-con-multipop]]).
- Il lemma dei sottoalberi disgiunti e le dimostrazioni di zig-zig e zig-zag sono dimostrate nell'appendice; per `DELETE` nelle slide c'è solo l'elenco dei passi (le cifre sono ricostruite in [[analisi-ammortizzata-degli-splay-tree]] dove possibile).
- Non è trattato l'array dinamico (altro esempio classico di analisi ammortizzata): TODO se verrà fatto a lezione.

## Domande da esame

- Che cos'è l'analisi ammortizzata? In cosa differisce dall'analisi del caso peggiore e dal caso medio?
- Dimostrare con l'aggregazione che $n$ operazioni su una pila con Multi-Pop costano $O(n)$. Perché il limite ingenuo $O(n^2)$ è largo?
- Dimostrare che $n$ incrementi di un contatore binario a $k$ bit costano $< 2n$ (somma geometrica). Perché non $n \cdot k$?
- Spiegare l'accantonamento sulla pila (tariffa 2/0/0) e sul contatore (set 2, reset 0). Perché il credito non è mai negativo?
- Definire il metodo del potenziale; dimostrare la somma telescopica e la condizione $\Phi(D_n) \ge \Phi(D_0)$. Scegliere $\Phi$ per pila e contatore e ricavare $\hat c$.
- Contatore con stato iniziale arbitrario: perché $S(n) \le 2n + b_0$?
- Splay tree: tre casi di splay; definire $d(x)$, $r(x)$, $\Phi$; calcolare $\Phi$ di un albero dato; calcolare $\hat c$ di uno splay su un esempio.
- Enunciare e dimostrare il lemma di accesso per zig, zig-zig, zig-zag (con il lemma dei sottoalberi disgiunti). Come si ottiene $O(\log n)$ dalla somma dei passi?
- Perché una singola operazione di splay tree può costare $\Theta(n)$ ma la sequenza no? Confrontare splay, AVL e rosso-neri.

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 1 di 8** · ← [[p-merge-sort|P-Merge-Sort (Merge Sort parallelo con P-Merge)]] · [[lezioni|Indice]] · [[analisi-ammortizzata|Analisi ammortizzata]] →
<!-- nav:fine -->
