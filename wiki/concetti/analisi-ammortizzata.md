---
tipo: concetto
importanza_esame: alta
prerequisiti: ["casi-di-complessita", "notazione-asintotica", "pila"]
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=2", "17 - Analisi ammortizzata.pdf#page=3", "17 - Analisi ammortizzata.pdf#page=4", "17 - Analisi ammortizzata.pdf#page=5", "17 - Analisi ammortizzata.pdf#page=28"]
---

# Analisi ammortizzata

> ⚠️ Notazione: le slide di questa lezione chiamano $T(n)$ il costo totale di una **sequenza** di $n$ operazioni, e usano la lettera $C$ per una costante (e di nuovo $C$ altrove). Nel resto del corso $T(n)$ è però il **tempo di un algoritmo su un input di dimensione $n$** (le ricorrenze delle lezioni 3–6, il lavoro $T_1$ della lezione 16), e il docente stesso ha notato che sovraccaricare il simbolo confonde. In questo wiki, per la lezione 17:
> - $S(n)$ = **costo totale reale** di una sequenza di $n$ operazioni (nelle slide: $T(n)$);
> - $c_i$ = costo reale della $i$-esima operazione;
> - $\hat c_i$ = costo **ammortizzato** della $i$-esima operazione (nelle slide $\hat c$ già con questo nome);
> - $K$ = costante indipendente da $n$ nei limiti $S(n) \le K\,n$ (nelle slide $C$);
> - $\Phi$, $D_i$ come nelle slide (potenziale e stato dopo l'operazione $i$).

## Definizione · [[17 - Analisi ammortizzata.pdf#page=2|p. 2]], [[17 - Analisi ammortizzata.pdf#page=4|4]]

Sia data una struttura dati con un insieme di operazioni ammissibili e uno stato iniziale fissato. Si esegue una **sequenza** di $n$ operazioni $o_1, \dots, o_n$, ciascuna sullo stato lasciato dalla precedente, con costi reali $c_1, \dots, c_n$.

- **Costo totale della sequenza:** $S(n) = \sum_{i=1}^{n} c_i$, nel caso peggiore su **tutte** le sequenze ammissibili di $n$ operazioni.
- **Domanda guida** (slide): qual è il massimo costo $S(n)$ di una sequenza di $n$ operazioni ammissibili?
- **Costo ammortizzato per operazione:** se vale $S(n) \le K \cdot n$ per ogni $n$ e ogni sequenza, con $K$ **indipendente da $n$**, allora

$$
\frac{S(n)}{n} \le K \quad\Longrightarrow\quad \text{costo ammortizzato } O(1) \text{ per operazione}
$$

La definizione generale è «il costo totale diviso il numero di operazioni»: se $S(n) \le n \cdot f(n)$ il costo ammortizzato è $O(f(n))$ (per gli splay tree $f(n) = \log n$).

> 🎯 Esame: **la garanzia riguarda la sequenza, non ciascuna singola operazione.** Una singola operazione può costare molto di più di $K$.

## Spiegazione · [[17 - Analisi ammortizzata.pdf#page=2|p. 2]]–[[17 - Analisi ammortizzata.pdf#page=5|5]]

### Perché serve · [[17 - Analisi ammortizzata.pdf#page=2|p. 2]]

Una singola operazione può essere molto costosa; ma se **modifica lo stato** della struttura, lo stesso costo **potrebbe non ripetersi** alla prossima esecuzione. Il caso peggiore *di ogni operazione presa isolatamente* può quindi essere troppo pessimista: moltiplicarlo per $n$ dà un limite corretto ma largo. Si studia invece il costo dell'**intera sequenza**.

### Un esempio numerico · [[17 - Analisi ammortizzata.pdf#page=3|p. 3]]

Dieci operazioni, con costi reali 1, 1, 1, **8**, 1, 1, 1, **6**, 1, 1:

$$
S(10) = 8 \cdot 1 + 8 + 6 = 22, \qquad \frac{22}{10} = 2{,}2
$$

Il caso peggiore di un'operazione è 8, ma il costo medio sulla sequenza è 2,2. Il numero 2,2 è però **solo un esempio**: l'analisi ammortizzata deve dimostrare un limite valido per **ogni** sequenza ammissibile, non misurarne una.

![[17-analisi-ammortizzata-p3-costo-sequenza.png]]
*Dieci operazioni: costi 1, 1, 1, 8, 1, 1, 1, 6, 1, 1; media 2,2 (slide p. 3).*

### Ammortizzato ≠ caso medio · [[17 - Analisi ammortizzata.pdf#page=4|p. 4]]

| | Cosa si media | Garanzia |
|---|---|---|
| **Caso medio** ([[casi-di-complessita]]) | **media probabilistica** su input o esecuzioni (serve una distribuzione) | vale **in media**; una singola esecuzione può essere molto peggiore |
| **Ammortizzata** | **somma dei costi** di una sequenza, nel caso peggiore | limite **deterministico** per ogni sequenza: nessuna probabilità, nessuna ipotesi sull'input |

L'ammortizzata è dunque una garanzia sul **caso peggiore**, ma sulla sequenza anziché sulla singola operazione; è più forte del caso medio perché non assume nulla sulla distribuzione.

### Tre metodi, stessi costi reali · [[17 - Analisi ammortizzata.pdf#page=5|p. 5]], [[17 - Analisi ammortizzata.pdf#page=28|28]]

I costi **reali** non cambiano: cambiano gli **strumenti della dimostrazione** del limite $S(n) \le K\,n$.

| Metodo | Idea | Pagina |
|---|---|---|
| **Aggregazione** | si guarda il costo totale di una sequenza di operazioni e poi lo si divide per $n$ | [[metodo-dell-aggregazione]] |
| **Accantonamento** | ogni operazione paga una **tariffa**; il surplus è messo da parte come **credito** | [[metodo-dell-accantonamento]] |
| **Potenziale** | una funzione $\Phi$ dello stato misura l'«energia» (credito) accumulata nella struttura | [[metodo-del-potenziale]] |

Applicati agli stessi esempi — [[pila-con-multipop]] e [[contatore-binario]] — i tre metodi danno **lo stesso limite** $O(1)$ ammortizzato (slide p. 28). Poi il potenziale si applica a una struttura più complessa, lo [[analisi-ammortizzata-degli-splay-tree|splay tree]].

### Come scegliere il metodo

> 🧩 Mia sintesi: l'**aggregazione** è la più semplice quando basta un conteggio globale ma tratta tutte le operazioni allo stesso modo (calcola un solo costo medio $S(n)/n$); accantonamento e potenziale permettono **tariffe diverse per operazioni diverse** (PUSH 2, POP 0) e sono più adatti a strutture complesse. Il potenziale è l'accantonamento senza dover «contare monete»: il credito è una funzione dello stato.

## Perché importa · [[17 - Analisi ammortizzata.pdf#page=2|p. 2]]

Molte strutture dati efficienti sono efficienti **solo in questo senso**: un array dinamico che raddoppia la capacità, una pila con svuotamento, un contatore, gli [[splay-tree|splay tree]] (che non hanno vincoli di bilanciamento ma sono $O(\log n)$ ammortizzati). Senza l'analisi ammortizzata si sarebbe costretti a giudicarle dal loro caso peggiore isolato, troppo pessimistico.

## Connessioni

- [[casi-di-complessita]]: il caso peggiore e il caso medio, qui si aggiunge il costo ammortizzato.
- [[notazione-asintotica]]: $S(n) \le K n$ significa $S(n) = O(n)$.
- [[array-dinamico]]: altro esempio classico (non trattato in questa lezione).

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 2 di 8** · ← [[lezione-17-analisi-ammortizzata|Lezione 17: introduzione e riepilogo]] · [[lezioni|Indice]] · [[metodo-dell-aggregazione|Metodo dell'aggregazione]] →
<!-- nav:fine -->
