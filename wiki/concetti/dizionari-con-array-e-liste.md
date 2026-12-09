---
tipo: concetto
importanza_esame: alta
prerequisiti: [dizionario, array, lista-concatenata]
fonti_pdf: ["18 - Dizionari.pdf#page=8", "18 - Dizionari.pdf#page=9", "18 - Dizionari.pdf#page=10", "18 - Dizionari.pdf#page=11", "18 - Dizionari.pdf#page=12"]
---

# Dizionari con array e liste

## Definizione · [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]], [[18 - Dizionari.pdf#page=12|p. 12]]

Un dizionario può essere rappresentato da un array di record o riferimenti, oppure da nodi concatenati. Nell'array ordinato i record attivi sono memorizzati per chiave crescente.

## Spiegazione · [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]], [[18 - Dizionari.pdf#page=11|p. 11]], [[18 - Dizionari.pdf#page=12|p. 12]]

| Operazione | Array non ordinato | Array ordinato |
|---|---|---|
| SEARCH | Scansione sequenziale, $O(n)$ | Ricerca binaria, $O(\lg n)$ |
| INSERT | Scrivi nel primo slot libero noto, $O(1)$ | Trova la posizione e sposta il suffisso, $O(n)$ |
| DELETE | Copia l'ultimo elemento nello slot da liberare, $O(1)$ | Sposta il suffisso per chiudere il vuoto, $O(n)$ |
| MIN, MAX | Scansione, $O(n)$ | Prima o ultima cella, $O(1)$ |
| SUCCESSOR, PREDECESSOR | Scansione, $O(n)$ | Indice adiacente o NIL all'estremo, $O(1)$ |

Qui $n$ è il numero di record. Nell'array non ordinato si conoscono lo slot libero per INSERT e la posizione di $x$ per DELETE. Con crescita geometrica INSERT in coda costa $O(1)$ ammortizzato. L'eventuale controllo dei duplicati è escluso. Nell'array ordinato la posizione di $x$ è già nota per DELETE, SUCCESSOR e PREDECESSOR.

Una lista concatenata contiene nodi con i campi `entry` (riferimento al record) e `next` (nodo successivo). Nella figura `first` punta al nodo di Peter (404-455-8954), seguito da John (770-786-9899) e da altri nodi. SEARCH per chiave scandisce la lista in $O(n)$. Nella lista doppiamente concatenata DELETE costa $O(1)$ se è noto il riferimento al nodo.

La lista cresce senza capacità prefissata e senza richiedere un blocco contiguo di memoria. Occupa spazio per uno o due puntatori per nodo e conserva i costi di navigazione della lista.

Un array può contenere record $(\text{chiave},\text{valore})$ oppure riferimenti ai record. Nelle celle 0, 1, 2 dell'esempio si trovano rispettivamente (2317, Luca), (5080, Sara), (1042, Anna). Per `SEARCH(1042)` il record si trova all'indice 2. Un array dinamico può crescere, con costi di ricerca e, se ordinato, di spostamento.

## Derivazioni · [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]]

### Array non ordinato · [[18 - Dizionari.pdf#page=8|p. 8]]

🧩 In RAM, SEARCH assente legge e confronta $n$ chiavi. MIN e MAX inizializzano il candidato con il primo record e fanno $n-1$ confronti. Per SUCCESSOR si scartano chiavi minori o uguali a quella data e si conserva la minima fra le rimanenti. PREDECESSOR applica il criterio simmetrico. Una scansione esamina $n$ record e impiega un numero costante di operazioni per record.

INSERT scrive una cella e aggiorna la dimensione. DELETE fa al più una copia dall'ultima cella e aggiorna la dimensione. Il raddoppio di capacità aggiunge copie solo alle soglie $1,2,4,\ldots$ e per $q$ inserimenti vale

$$
\begin{aligned}
S(q)&\le q+\sum_{j=0}^{r}2^j &&\text{(scritture e copie, se avviene almeno un raddoppio)}\\
&=q+2^{r+1}-1 &&\text{(somma geometrica)}\\
&<3q &&\text{(l'ultima capacità copiata }2^r<q\text{).}
\end{aligned}
$$

Qui $S(q)$ conta scritture di record. Senza raddoppio sono $q$. Dividendo per $q$ si ottengono meno di tre scritture per inserimento in media sulla sequenza, quindi $O(1)$ ammortizzato. È il meccanismo dell'[[array-dinamico]].

### Array ordinato · [[18 - Dizionari.pdf#page=9|p. 9]]

🧩 La ricerca binaria dimezza l'intervallo residuo a ogni confronto. Dopo $i$ dimezzamenti restano al più $\lfloor n/2^i\rfloor$ candidati. Per $n\ge2$ bastano $\lfloor\lg n\rfloor+1\le2\lg n$ passi.

Per inserire in posizione $i$ si spostano $n-i$ record. Per eliminare dalla stessa posizione si spostano $n-i-1$ record. Si usano indici da 0 e l'analisi di inserimento conta gli spostamenti con capacità disponibile. All'inizio dell'array si hanno rispettivamente $n$ e $n-1$ spostamenti. Nell'inserimento la ricerca della posizione aggiunge $O(\lg n)$ e il totale resta $O(n)$. In coda non si sposta alcun record. MIN, MAX e gli adiacenti accedono a una cella dopo controlli costanti.

Con tre record, la rimozione in posizione 0 richiede due spostamenti nell'array ordinato e una copia in quello non ordinato. Un predecessore del primo record restituisce NIL senza accedere all'indice $-1$.

### Lista concatenata · [[18 - Dizionari.pdf#page=10|p. 10]]

🧩 Nel caso di chiave assente si parte da `first` e si effettuano $n$ confronti e $n$ avanzamenti lungo `next` fino a NIL. Con il nodo già noto, una lista doppia ricollega al più i due vicini e aggiorna gli eventuali estremi. Il numero di aggiornamenti è indipendente da $n$.

## Perché importa · [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]]

I costi di un'operazione dato il record si applicano dal momento in cui il chiamante ne possiede la posizione o il riferimento. Cercarlo prima può dominare il costo complessivo.

## Connessioni · [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]]

- [[ricerca-binaria]] spiega il dimezzamento.
- [[lista-concatenata]] descrive collegamenti e ricollegamenti.
- [[analisi-ammortizzata]] separa il costo di un singolo ridimensionamento da quello della sequenza.

## Fonti · [[18 - Dizionari.pdf#page=8|p. 8]], [[18 - Dizionari.pdf#page=9|p. 9]], [[18 - Dizionari.pdf#page=10|p. 10]], [[18 - Dizionari.pdf#page=11|p. 11]], [[18 - Dizionari.pdf#page=12|p. 12]]

- [[lezione-18-dizionari]]

<!-- nav:inizio -->
---
**Lezione 18 · pagina 3 di 5** · ← [[dizionario|Dizionario]] · [[lezioni|Indice]] · [[tabella-a-indirizzamento-diretto|Tabella a indirizzamento diretto]] →
<!-- nav:fine -->
