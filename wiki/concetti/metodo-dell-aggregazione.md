---
tipo: concetto
importanza_esame: alta
prerequisiti: ["analisi-ammortizzata", "pila-con-multipop", "contatore-binario"]
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=6", "17 - Analisi ammortizzata.pdf#page=7", "17 - Analisi ammortizzata.pdf#page=8", "17 - Analisi ammortizzata.pdf#page=9", "17 - Analisi ammortizzata.pdf#page=10", "17 - Analisi ammortizzata.pdf#page=13", "17 - Analisi ammortizzata.pdf#page=14", "17 - Analisi ammortizzata.pdf#page=15", "17 - Analisi ammortizzata.pdf#page=16"]
---

# Metodo dell'aggregazione

Notazione di questa lezione: $S(n)$ costo totale reale di $n$ operazioni (nelle slide $T(n)$), $K$ costante ([[analisi-ammortizzata]], riquadro ⚠️).

## Definizione · [[17 - Analisi ammortizzata.pdf#page=6|p. 6]]

Il metodo dell'**aggregazione** considera il **costo totale della sequenza peggiore di $n$ operazioni** e poi lo divide per $n$. Tre passi:
1. **fissare** lo stato iniziale e le operazioni ammesse;
2. **contare il costo complessivo**, senza sommare $n$ casi peggiori *indipendenti* (il caso peggiore di un'operazione non si ripete in tutte);
3. **dividere** il limite superiore per $n$: quello è il costo ammortizzato medio, uguale per tutte le operazioni.

> 🎯 Esame: l'errore tipico è moltiplicare il caso peggiore di una operazione per $n$. Il limite è corretto ma **troppo largo**: è l'«analisi ingenua» confrontata sotto.

## Spiegazione · [[17 - Analisi ammortizzata.pdf#page=7|p. 7]]–[[17 - Analisi ammortizzata.pdf#page=16|16]]

### Esempio 1 — Pila con Multi-Pop · [[17 - Analisi ammortizzata.pdf#page=7|p. 7]]–[[17 - Analisi ammortizzata.pdf#page=10|10]]

Modello di costo di [[pila-con-multipop]] (pila inizialmente vuota, $s$ = numero di elementi presenti): contiamo gli inserimenti e le rimozioni **effettive**.

| Operazione | Costo reale |
|---|---|
| `PUSH(x)` | 1 |
| `POP()` su pila non vuota | 1 |
| `MULTIPOP(k)` | $\min(k, s)$ |

**Il limite ingenuo** (p. 9). In $n$ operazioni la pila contiene al più $n$ elementi, quindi una `MULTIPOP` costa al più $n$. Moltiplicando il massimo costo singolo per il numero di chiamate:

$$
S(n) \le n \cdot n = O(n^2)
$$

È corretto ma **non stretto**: una `MULTIPOP` costosa rimuove molti elementi e **non può ripetere lo stesso costo** senza nuovi inserimenti.

#### Derivazione — $S(n) \le 2n$ contando gli eventi · [[17 - Analisi ammortizzata.pdf#page=8|p. 8]], [[17 - Analisi ammortizzata.pdf#page=10|10]]
**Fonte:** slide (formula $p + r \le 2p \le 2n$)
**Si parte da:** ogni unità di costo è un **evento elementare**: un inserimento o una rimozione effettiva di un elemento. Sia $p$ il numero di inserimenti e $r$ il numero di rimozioni effettive nella sequenza (la pila parte vuota)

$$
\begin{aligned}
r &\le p && \text{ogni elemento può essere estratto al più una volta per ogni volta che è stato inserito} \\
p &\le n && \text{solo le } \texttt{PUSH} \text{ inseriscono, e ci sono al più } n \text{ operazioni} \\
S(n) &= p + r && \text{il costo totale è il numero di eventi elementari} \\
&\le 2p \le 2n && r \le p \text{ e } p \le n
\end{aligned}
$$

Quindi $S(n)/n \le 2 \Rightarrow O(1)$ per operazione.

**Valori concreti** (slide p. 8): 4 `PUSH`, poi due `MULTIPOP(3)`: 6 operazioni, **8 eventi** (4 inserimenti + 3 rimozioni + 1 rimozione). La seconda `MULTIPOP(3)` rimuove solo 1 elemento: non può rimuovere elementi già rimossi. Qui $p = 4$, $r = 4$, $S = 8 = 2p$.
**Il limite è stretto:** $n$ operazioni `PUSH` costano $n$, quindi $S(n) = \Theta(n)$. Il **costo fisso per chiamata** (la gestione della chiamata, per esempio) non cambia l'ordine di crescita: aggiunge una costante per operazione, cioè al più $K'\,n$ in totale.
**Sanity check:** [[analisi_ammortizzata.py]] esegue sequenze casuali di $n = 10, 100, 1000, 10000$ operazioni e verifica $S(n) \le 2p \le 2n$ ogni volta; il costo massimo di una singola operazione nelle sequenze del codice è molto maggiore di 2, ma il costo medio resta $\le 2$.
**Ipotesi:** pila inizialmente vuota; costo unitario per ogni inserimento/rimozione.

### Esempio 2 — Contatore binario · [[17 - Analisi ammortizzata.pdf#page=11|p. 11]]–[[17 - Analisi ammortizzata.pdf#page=16|16]]

Modello di costo di [[contatore-binario]] ($k$ bit, $A[0]$ è il bit meno significativo): **ogni inversione di bit costa 1** (il costo del controllo del ciclo è dello stesso ordine). Un `INCREMENT` può invertire tutti i $k$ bit (da `0111` a `1000` costa 4; anche `1111` → `0000` costa 4), quindi il costo massimo di un incremento è **lineare in $k$** (p. 13). **Il limite ingenuo:** $S(n) \le n \cdot k$. Si può ottenere un limite molto più stretto?

#### Derivazione — Quante volte cambia ciascun bit · [[17 - Analisi ammortizzata.pdf#page=14|p. 14]], [[17 - Analisi ammortizzata.pdf#page=15|15]]
**Fonte:** slide (tabella di 8 incrementi da `0000` su 4 bit: costo totale 15)
**Si parte da:** il contatore parte da 0 e l'incremento fa cambiare i bit come la rappresentazione binaria di $1, 2, 3, \dots$

Osservazione: il bit $A[j]$ cambia valore **una volta ogni $2^j$ incrementi** (il bit meno significativo a ogni incremento, il successivo ogni 2, poi ogni 4, …). Per $n = 8$ incrementi su 4 bit:

| Bit | Cambia ogni | Inversioni in 8 incrementi |
|---|---|---|
| $A[0]$ | 1 incremento | 8 |
| $A[1]$ | 2 incrementi | 4 |
| $A[2]$ | 4 incrementi | 2 |
| $A[3]$ | 8 incrementi | 1 |
| **totale** | | **15** (e non $8 \times 4 = 32$) |

La slide p. 14 mostra la stessa cosa riga per riga: la colonna *Flip* è il costo della **singola** operazione (non il costo cumulativo): $1, 2, 1, 3, 1, 2, 1, 4$ — somma 15.

#### Derivazione — $S(n) < 2n$ · [[17 - Analisi ammortizzata.pdf#page=16|p. 16]]
**Fonte:** slide (somma geometrica, risultato $T(n) \le 2n$ e $T(n) \ge n$)
**Si parte da:** in $n$ incrementi il bit $A[j]$ si inverte $\lfloor n/2^j \rfloor$ volte

$$
\begin{aligned}
S(n) &= \sum_{j=0}^{k-1} \left\lfloor \frac{n}{2^j} \right\rfloor && \text{somma delle inversioni di tutti i bit} \\
&< \sum_{j=0}^{k-1} \frac{n}{2^j} && \lfloor x \rfloor \le x \text{ (stretto per almeno un } j\text{)} \\
&< n \sum_{j=0}^{\infty} \frac{1}{2^j} && \text{aggiungo termini positivi} \\
&= 2n && \text{serie geometrica di ragione } 1/2: \textstyle\sum_{j \ge 0} 2^{-j} = 2
\end{aligned}
$$

**Limite inferiore:** ogni incremento cambia **almeno il bit meno significativo**, quindi $S(n) \ge n$. Complessivamente $n \le S(n) < 2n$: $S(n) = \Theta(n)$, costo ammortizzato $\Theta(1)$ per incremento (contro il $\Theta(k)$ del caso peggiore singolo).

**Valori concreti:** $n = 8$: $\sum \lfloor 8/2^j\rfloor = 8 + 4 + 2 + 1 = 15 < 16 = 2n$.
**Sanity check:** [[analisi_ammortizzata.py]]: il bit $j$ cambia esattamente $\lfloor n/2^j \rfloor$ volte e $S(n)$ vale 197 per $n = 100$, 1994 per $n = 1000$, 24684 per $n = 12345$ (sempre sotto $2n$).
**Ipotesi:** contatore a $k$ bit con $k$ abbastanza grande da non andare in overflow (con overflow il conteggio si ferma a $\lfloor n/2^j\rfloor$ solo per $j < k$, che è comunque un limite superiore); partenza da 0.

#### Se il contatore non parte da zero · [[17 - Analisi ammortizzata.pdf#page=47|p. 47]] (appendice)
Se all'inizio ci sono $b_0$ bit a 1 (e alla fine $b_n$), il costo iniziale può pesare: un incremento da `111…1` costa $k$. Il costo totale è $S(n) \le 2n + b_0$ (derivazione col potenziale in [[metodo-del-potenziale]]); se $k = O(n)$ allora $S(n) = O(n)$ **qualunque sia il valore iniziale**.

## Perché importa · [[17 - Analisi ammortizzata.pdf#page=6|p. 6]]

L'aggregazione è l'analisi ammortizzata **più elementare**: richiede solo di saper contare il costo totale con un argomento globale (eventi elementari, somma geometrica). Fa vedere con chiarezza *perché* il caso peggiore singolo è un limite largo: le operazioni costose sono rare e **si «pagano» con le operazioni economiche precedenti**.

## Connessioni

- [[metodo-dell-accantonamento]] e [[metodo-del-potenziale]]: stessi esempi, strumento diverso, stesso risultato.
- [[pila-con-multipop]], [[contatore-binario]]: le strutture analizzate.
- [[analisi-ammortizzata]]: definizione generale.

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 3 di 8** · ← [[analisi-ammortizzata|Analisi ammortizzata]] · [[lezioni|Indice]] · [[pila-con-multipop|Pila con MULTIPOP]] →
<!-- nav:fine -->
