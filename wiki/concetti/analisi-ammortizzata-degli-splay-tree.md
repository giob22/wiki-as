---
tipo: concetto
importanza_esame: alta
prerequisiti: ["metodo-del-potenziale", "splay-tree", "splay", "left-rotate", "albero-binario-di-ricerca"]
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=29", "17 - Analisi ammortizzata.pdf#page=30", "17 - Analisi ammortizzata.pdf#page=37", "17 - Analisi ammortizzata.pdf#page=38", "17 - Analisi ammortizzata.pdf#page=41", "17 - Analisi ammortizzata.pdf#page=42", "17 - Analisi ammortizzata.pdf#page=43", "17 - Analisi ammortizzata.pdf#page=44"]
---

# Analisi ammortizzata degli splay tree

Notazione: $c$ costo reale (numero di rotazioni), $\hat c$ costo ammortizzato, $\Phi$ potenziale, $d(x)$ numero di nodi del sottoalbero radicato in $x$, $r(x) = \log_2 d(x)$ rango di $x$ ([[analisi-ammortizzata]], riquadro ⚠️ per il simbolo del costo totale della sequenza).

## Definizione · [[17 - Analisi ammortizzata.pdf#page=29|p. 29]], [[17 - Analisi ammortizzata.pdf#page=38|38]]

Uno **splay tree** ([[splay-tree]]) è un [[albero-binario-di-ricerca]] che **non impone altri vincoli** sulla disposizione degli elementi: niente altezze, niente colori. Ogni volta che si accede a un elemento, l'albero viene **riaggiustato** in modo che quell'elemento finisca **nella radice**. Una singola ricerca può costare $\Theta(n)$, ma gli accessi successivi **beneficiano della riorganizzazione**. Si dimostrerà $O(\log n)$ **ammortizzato**, non $O(\log n)$ nel caso peggiore di ogni operazione.

**Potenziale** (p. 38):
- $d(x)$ = numero di nodi del sottoalbero radicato in $x$, **incluso $x$**;
- **rango** $r(x) = \log_2 d(x)$;
- **potenziale** $\Phi(T) = \sum_{x \in T} r(x)$, la somma dei ranghi di **tutti** i nodi.

Una foglia ha $d = 1$ e quindi rango 0. Il potenziale è **non negativo** e vale **zero** per un albero vuoto o con un solo nodo: la condizione $\Phi(D_n) \ge \Phi(D_0)$ di [[metodo-del-potenziale]] vale partendo da albero vuoto.

## Spiegazione · [[17 - Analisi ammortizzata.pdf#page=30|p. 30]]–[[17 - Analisi ammortizzata.pdf#page=37|37]]

### L'operazione splay: i tre casi · [[17 - Analisi ammortizzata.pdf#page=30|p. 30]], [[17 - Analisi ammortizzata.pdf#page=31|31]], [[17 - Analisi ammortizzata.pdf#page=32|32]], [[17 - Analisi ammortizzata.pdf#page=33|33]]

L'operazione $\textsc{Splay}(T, x)$ esegue una serie di **rotazioni** ([[left-rotate]]) che portano $x$ nella radice; $y$ è il padre di $x$ e $z$ il nonno (se esiste). Si ripete finché $x$ è la radice; i casi speculari sono simmetrici ([[splay]] per lo pseudocodice e l'animazione):

| Caso | Quando | Rotazioni | Costo reale $c$ |
|---|---|---|---|
| **I — zig** | $x$ è figlio della radice | una rotazione sul padre | 1 |
| **II — zig-zig** | $x$ e $y$ sono entrambi figli sinistri oppure entrambi destri | prima sul **nonno** ($z$), poi sul padre originario ($y$) | 2 |
| **III — zig-zag** | $x$ e $y$ sono figli in direzioni opposte | prima sul **padre**, poi sul nonno | 2 |

Le rotazioni **non cambiano l'ordine delle chiavi** (per il caso zig: $\alpha < y < \beta < x < \gamma$ prima e dopo). Per uno zig-zig a sinistra: `Right-Rotate(z)`, poi `Right-Rotate(y)`; per uno zig-zag con $x$ figlio sinistro di $y$ e $y$ figlio destro di $z$: `Right-Rotate(y)`, poi `Left-Rotate(z)`. Lo zig può avvenire **solo alla fine**: è l'ultimo passo, quando $x$ è figlio della radice.

![[17-analisi-ammortizzata-p31-zig.png]]
*Splay, caso I (zig): la rotazione sinistra su $y$ porta $x$ al suo posto (slide p. 31).*

### Le operazioni del dizionario · [[17 - Analisi ammortizzata.pdf#page=34|p. 34]], [[17 - Analisi ammortizzata.pdf#page=35|35]], [[17 - Analisi ammortizzata.pdf#page=36|36]]

- **Ricerca:** dopo aver cercato una chiave, si esegue lo splay sul nodo che la contiene. Se la chiave **manca**, si porta in radice **l'ultimo nodo non NIL visitato** (non necessariamente una foglia). Se l'albero è vuoto non si fa splay.
- **Inserimento:** `INSERT(T, z)`: `TREE-INSERT(T, z)`, poi `SPLAY(T, z)`. La visita BST trova il punto di inserimento; le rotazioni conservano l'ordine.
- **Eliminazione** (variante di questa lezione): si porta il nodo da eliminare in radice con `SPLAY`; lo si rimuove; si ricongiungono i sottoalberi: (1) si separano sinistro e destro; (2) si porta in radice il **massimo del sottoalbero sinistro**; (3) si collega il sottoalbero destro come figlio destro di quel massimo. Se la sinistra è vuota si restituisce la destra. Se la chiave manca, si fa lo splay dell'ultimo nodo visitato.

> ⚠️ Contraddizione: la lezione 12 ([[splay-tree-operazioni]]) definiva `Splay-Tree-Delete(T, z)` come `Tree-Delete(z)` seguita da `Splay(T, p[z])`. La lezione 17 usa un'eliminazione diversa (splay del nodo, poi «join» dei due sottoalberi). Sono due varianti valide della stessa operazione; la dimostrazione ammortizzata qui è per la variante della lezione 17.

### Esempio di calcolo del potenziale · [[17 - Analisi ammortizzata.pdf#page=38|p. 38]], [[17 - Analisi ammortizzata.pdf#page=39|39]]

Si calcola $d(x)$ per ogni nodo, poi si sommano i logaritmi. Poiché $\sum_x \log_2 d(x) = \log_2 \prod_x d(x)$, basta il **prodotto delle dimensioni**:
- **catena di 4 nodi** ($d = 4, 3, 2, 1$): $\Phi = \log_2 (4 \cdot 3 \cdot 2 \cdot 1) = \log_2 24 \approx 4{,}58$;
- **albero «più bilanciato» di 4 nodi** (slide p. 39: radice 3 con $d = 4$; figlio sinistro 2 con $d = 2$ che ha come figlio sinistro 1 con $d = 1$; figlio destro 4 con $d = 1$): $\Phi = \log_2(4 \cdot 2 \cdot 1 \cdot 1) = \log_2 8 = 3$.

**La forma influenza il potenziale:** gli alberi alti e sbilanciati hanno potenziale alto, quelli bilanciati basso. Questo è il punto: un accesso costoso (nodo profondo) **riduce il potenziale** perché lo splay riequilibra l'albero.

### Perché il potenziale · [[17 - Analisi ammortizzata.pdf#page=37|p. 37]]

Una singola operazione è costosa perché il nodo è molto lontano dalla radice; ma le rotazioni **modificano la forma** dell'albero e la nuova configurazione può favorire gli accessi successivi. Il potenziale tiene conto del **cambiamento strutturale** oltre al costo reale.

### Esempio di costo ammortizzato · [[17 - Analisi ammortizzata.pdf#page=40|p. 40]]

Catena di 5 nodi, $\textsc{Splay}(5)$ sul nodo più profondo: **4 rotazioni** (due zig-zig).

![[17-analisi-ammortizzata-p40-esempio-splay-5.png]]
*Catena $1 \to 2 \to 3 \to 4 \to 5$ prima e dopo $\textsc{Splay}(5)$ (slide p. 40).*

| Rotazioni $c$ | $\Phi$ prima | $\Phi$ dopo | $\Delta\Phi$ |
|---|---|---|---|
| 4 | 6,907 | 5,322 | $-1{,}585$ |

$$
\begin{aligned}
\Phi_{\text{prima}} &= \log_2(5 \cdot 4 \cdot 3 \cdot 2 \cdot 1) = \log_2 120 \approx 6{,}907 && d = 5, 4, 3, 2, 1 \\
\Phi_{\text{dopo}} &= \log_2(5 \cdot 4 \cdot 2 \cdot 1 \cdot 1) = \log_2 40 \approx 5{,}322 && \text{radice } 5 \text{ con figlio } 2\ (d = 4), \text{ che ha figli } 1\ (d=1) \text{ e } 4\ (d = 2, \text{ con figlio } 3) \\
\hat c &= c + \Phi_{\text{dopo}} - \Phi_{\text{prima}} = 4 + (5{,}322 - 6{,}907) \approx 2{,}415 && \text{definizione di costo ammortizzato}
\end{aligned}
$$

Il costo reale è 4 ma il costo ammortizzato solo 2,415: l'albero è **diventato meno sbilanciato**, il potenziale è sceso e ha «pagato» parte delle rotazioni.
**Sanity check:** [[analisi_ammortizzata.py]] riproduce 6,907, 5,322, $\Delta\Phi = -1{,}585$, $\hat c = 2{,}415$, 4 rotazioni.

![[animazione-splay-ammortizzato.svg]]

> 🧩 Animazione generata da me ([[genera_animazioni.py]]) sull'istanza della slide p. 40: dopo ogni rotazione dello Splay(5) si vedono le dimensioni $d$ dei nodi, il potenziale $\Phi$ e il costo ammortizzato corrente.

## Derivazioni

### Derivazione — Lemma di accesso: limite ammortizzato di un passo · [[17 - Analisi ammortizzata.pdf#page=41|p. 41]]
**Fonte:** slide (tabella), dimostrazione nell'appendice pp. 48–54
**Si parte da:** [[metodo-del-potenziale]] con $\Phi = \sum r$; $\Delta r = r'(x) - r(x)$, dove $r$ è il rango *prima* del passo e $r'$ *dopo*. In ogni passo **cambiano rango soltanto i nodi coinvolti** ($x$, $y$ e, nei casi II e III, $z$): gli altri nodi mantengono lo stesso sottoalbero.

> 🎯 **Lemma di accesso:** il costo ammortizzato di un passo è limitato dall'aumento del rango del nodo $x$ che sale.
>
> | Passo | Rotazioni | Limite ammortizzato |
> |---|---|---|
> | Zig | 1 | $1 + 3\,\Delta r$ |
> | Zig-zig | 2 | $3\,\Delta r$ |
> | Zig-zag | 2 | $3\,\Delta r$ |

**Strumento 1 — lemma dei sottoalberi disgiunti** · [[17 - Analisi ammortizzata.pdf#page=48|p. 48]]. Due sottoalberi disgiunti, di dimensioni positive $a$ e $b$, contenuti in un insieme di $m$ nodi: $\log_2 a + \log_2 b \le 2\log_2 m - 2$.

$$
\begin{aligned}
a \cdot b &\le \left(\frac{a+b}{2}\right)^2 && \text{AM–GM: } \sqrt{ab} \le (a+b)/2 \\
&\le \frac{m^2}{4} && a + b \le m \text{ (disgiunti, dentro } m \text{ nodi)} \\
\log_2 a + \log_2 b &\le 2\log_2 m - 2 && \log_2 \text{ di entrambi i membri; } \log_2(m^2/4) = 2\log_2 m - 2
\end{aligned}
$$

Questa disuguaglianza permette di **compensare entrambe le rotazioni** di un passo doppio.

#### Caso I — zig · [[17 - Analisi ammortizzata.pdf#page=49|p. 49]]
Solo $x$ e $y$ cambiano rango; il **nuovo sottoalbero di $x$ coincide con il vecchio sottoalbero di $y$**: $r'(x) = r(y)$. Dopo la rotazione $y$ è figlio di $x$, quindi $r'(y) \le r'(x)$.

$$
\begin{aligned}
\Delta\Phi &= r'(x) + r'(y) - r(x) - r(y) && \text{solo } x \text{ e } y \text{ cambiano rango} \\
&= r'(y) - r(x) && r'(x) = r(y) \\
&\le r'(x) - r(x) = \Delta r && r'(y) \le r'(x) \\
\hat c &= 1 + \Delta\Phi \le 1 + \Delta r \le 1 + 3\,\Delta r && c = 1 \text{ rotazione; } \Delta r \ge 0
\end{aligned}
$$

($\Delta r \ge 0$ perché $x$ sale e il suo sottoalbero cresce.) Lo zig costa una rotazione e compare **solo alla fine**: perciò il termine «+1» si paga **una sola volta per splay**.

#### Caso II — zig-zig · [[17 - Analisi ammortizzata.pdf#page=50|p. 50]], [[17 - Analisi ammortizzata.pdf#page=51|51]]
Solo $x$, $y$, $z$ cambiano rango. Il **nuovo sottoalbero di $x$ ha gli stessi nodi del vecchio sottoalbero di $z$**: $r'(x) = r(z)$, quindi i due termini si cancellano.

$$
\begin{aligned}
\Delta\Phi &= r'(x) + r'(y) + r'(z) - r(x) - r(y) - r(z) \\
&= r'(y) + r'(z) - r(x) - r(y) && r'(x) = r(z) \text{ si cancellano} \\
&\le r'(x) + r'(z) - 2r(x) && r'(y) \le r'(x) \text{ e } r(y) \ge r(x) \\
\end{aligned}
$$

I sottoalberi di $x$ (vecchio) e di $z$ (nuovo) sono **disgiunti** ed entrambi contenuti nel nuovo sottoalbero di $x$ (in blu e arancio nella slide): per il lemma, $r(x) + r'(z) \le 2r'(x) - 2$. Allora

$$
\begin{aligned}
\Delta\Phi &\le \bigl[r(x) + r'(z)\bigr] + r'(x) - 3r(x) && \text{riscrivo } -2r(x) = r(x) - 3r(x) \\
&\le 2r'(x) - 2 + r'(x) - 3r(x) && \text{lemma} \\
&= 3\,\Delta r - 2 \\
\hat c &= 2 + \Delta\Phi \le 3\,\Delta r && c = 2 \text{ rotazioni}
\end{aligned}
$$

Il «$-2$» **paga le due rotazioni**: per questo il passo doppio non ha il termine $+1$.

#### Caso III — zig-zag · [[17 - Analisi ammortizzata.pdf#page=52|p. 52]], [[17 - Analisi ammortizzata.pdf#page=53|53]]
Dopo la doppia rotazione $y$ e $z$ sono figli di $x$ e anche qui $r'(x) = r(z)$. I nuovi sottoalberi di $y$ e $z$ sono **disgiunti** e contenuti nel nuovo sottoalbero di $x$.

$$
\begin{aligned}
\Delta\Phi &= r'(y) + r'(z) - r(x) - r(y) && r'(x) = r(z) \\
&\le r'(y) + r'(z) - 2r(x) && r(y) \ge r(x) \\
&\le 2r'(x) - 2 - 2r(x) && \text{lemma sui nuovi sottoalberi di } y, z \\
&= 2\,\Delta r - 2 \\
\hat c &= 2 + \Delta\Phi \le 2\,\Delta r \le 3\,\Delta r && c = 2 \text{; } \Delta r \ge 0
\end{aligned}
$$

**Sanity check:** [[analisi_ammortizzata.py]] esegue 2000 splay su alberi casuali di 2–40 nodi e verifica per l'intero splay $\hat c \le 1 + 3\,(r'(x) - r(x))$ (la disuguaglianza non è mai violata).
**Ipotesi:** chiavi distinte; costo reale = numero di rotazioni.

### Derivazione — Somma dei passi: $\hat c_{\text{splay}} = O(\log n)$ · [[17 - Analisi ammortizzata.pdf#page=42|p. 42]], [[17 - Analisi ammortizzata.pdf#page=54|54]]
**Fonte:** slide (formula $\hat c_{\text{splay}} \le 1 + 3(\log_2 n - r_0(x))$)
**Si parte da:** lo splay è una sequenza di $k$ passi; $r_i(x)$ è il rango di $x$ dopo $i$ passi; $x$ sale e il suo sottoalbero cresce, quindi $r_0(x) \le r_1(x) \le \dots \le r_k(x)$ e alla fine $x$ è radice: $r_k(x) = \log_2 n$

$$
\begin{aligned}
\sum_{i=1}^{k} \hat c_i &\le 1 + 3\sum_{i=1}^{k} \bigl[r_i(x) - r_{i-1}(x)\bigr] && \text{lemma su ogni passo; il «+1» solo per l'eventuale zig finale} \\
&= 1 + 3\bigl[r_k(x) - r_0(x)\bigr] && \text{somma telescopica: restano il rango finale e iniziale} \\
&= 1 + 3(\log_2 n - r_0(x)) && r_k(x) = \log_2 n \\
&\le 1 + 3\log_2 n && r_0(x) \ge 0 \\
&= O(\log n)
\end{aligned}
$$

**Valori concreti:** per la catena di 5 nodi, $n = 5$, $r_0(5) = \log_2 1 = 0$: limite $1 + 3\log_2 5 \approx 7{,}97$; costo ammortizzato effettivo $2{,}415$.

### Derivazione — Ricerca, inserimento ed eliminazione · [[17 - Analisi ammortizzata.pdf#page=43|p. 43]], [[17 - Analisi ammortizzata.pdf#page=55|55]]
**Fonte:** slide (appendice; sintesi in forma di elenco)
**Si parte da:** ciascuna operazione si riconduce a un numero **costante** di splay più la visita dell'albero.

- **SEARCH.** Le visite del cammino e le rotazioni dello splay sono **proporzionali**: se $x$ è a profondità $\ell$ le visite sono $\ell + 1$ e le rotazioni $\ell$ (ogni rotazione fa salire $x$ di un livello). Per contare **anche le visite** si **scala il potenziale** di una costante ($2\Phi$): il costo reale $2\ell + 1$ ha costo ammortizzato $2\hat c_{\text{splay}} + 1 = O(\log n)$.
- **INSERT.** `TREE-INSERT` aggiunge una foglia a profondità $\ell$ e aumenta di 1 la dimensione di ciascuno dei suoi $\ell$ antenati. Se $s_1 < s_2 < \dots < s_\ell$ sono le dimensioni **prima** dell'inserimento dei sottoalberi degli antenati (dal più basso alla radice) — **tutte distinte** perché ogni antenato contiene strettamente il precedente — allora $s_j + 1 \le s_{j+1}$ e l'aumento di potenziale è
$$
\sum_{j=1}^{\ell} \log_2 \frac{s_j + 1}{s_j} \le \sum_{j=1}^{\ell} \log_2 \frac{s_{j+1}}{s_j} = \log_2 \frac{n}{s_1} \le \log_2 n
$$
(prodotto telescopico, con $s_{\ell+1} := n$ il numero di nodi dopo l'inserimento); la nuova foglia ha rango 0. Poi lo splay costa $O(\log n)$ ammortizzati.
- **DELETE.** Lo splay iniziale e lo splay del **massimo a sinistra** hanno costo ammortizzato **logaritmico**. La **separazione** (togliere la radice) **non aumenta il potenziale** (si elimina un nodo e i ranghi degli altri non crescono). Il **join** (attaccare il sottoalbero destro come figlio destro del massimo) **aumenta solo il rango della nuova radice**, di al più $\log_2 n$.

> ⚠️ Salto non esplicitato: le slide dichiarano questi tre punti in forma di elenco; i passaggi di INSERT sono ricostruiti qui e quelli di DELETE sono solo riassunti (nessuna cifra nuova da dimostrare oltre ai due splay e all'aumento di $\le \log_2 n$).

### Derivazione — Risultato per una sequenza di $m$ operazioni · [[17 - Analisi ammortizzata.pdf#page=43|p. 43]]
**Fonte:** slide («$n$ è il massimo numero di nodi presenti, partendo da albero vuoto»; il costo di una singola operazione può essere $\Theta(n)$, il vincolo è sul costo totale)

$$
\begin{aligned}
\hat c_i &\le K' \log_2 (n + 1) && \text{ogni operazione: } 1 + 3\log_2 n \le 4\log_2(n+1) \text{ per } n \ge 1 \\
S(m) &\le \sum_{i=1}^{m} \hat c_i - \Phi(D_m) + \Phi(D_0) && \text{somma telescopica} \\
&\le \sum_{i=1}^{m} \hat c_i && \Phi(D_0) = 0 \text{ (albero vuoto) e } \Phi(D_m) \ge 0 \\
&= O\bigl(m \log (n+1)\bigr)
\end{aligned}
$$

Il «+1» dentro il logaritmo evita $\log 1 = 0$ quando l'albero ha un solo nodo. **Una singola operazione può costare $\Theta(n)$** (per esempio la prima ricerca sulla catena di $n$ nodi); il limite vale per la **somma**.
**Sanity check:** [[analisi_ammortizzata.py]]: partendo da una catena di $n = 1000$ nodi, $m = 3000$ ricerche casuali costano 35545 rotazioni, ben sotto il limite $m(1 + 3\log_2 n) + \Phi_0 \approx 101\,000$.
**Ipotesi:** albero inizialmente vuoto (o potenziale iniziale da aggiungere al limite); costo = rotazioni (le visite danno un fattore costante).

## Perché importa · [[17 - Analisi ammortizzata.pdf#page=44|p. 44]]

Lo splay tree mostra che **non serve garantire il bilanciamento ad ogni passo** per avere $O(\log n)$ ammortizzato, e che **si adatta alla storia degli accessi**: le chiavi usate di recente stanno vicino alla radice ([[splay-tree]], working set). Il prezzo è che una **singola** ricerca può costare $\Theta(n)$.

### Confronto con BST, AVL e rosso-neri · [[17 - Analisi ammortizzata.pdf#page=44|p. 44]]

| Caratteristica | BST | AVL | Rosso-neri | Splay |
|---|---|---|---|---|
| Vincolo di bilanciamento | No | Sì | Sì | **No** |
| Metadati di bilanciamento | No | Altezza / BF | Colore | **No** |
| Ricerca: caso peggiore | $O(n)$ | $O(\log n)$ | $O(\log n)$ | $O(n)$ |
| Costo ammortizzato per operazione | $O(n)$ | $O(\log n)$ | $O(\log n)$ | $O(\log n)$ |
| Si adatta agli accessi | No | No | No | **Sì** |

([[albero-rosso-nero]] per l'albero rosso-nero; l'AVL non ha una pagina in questo wiki.)

## Connessioni

- [[metodo-del-potenziale]]: la tecnica; [[splay]] e [[splay-tree-operazioni]]: gli algoritmi (lezione 12).
- [[albero-binario-di-ricerca]], [[albero-rosso-nero]]: alternative con bilanciamento esplicito.

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 8 di 8** · ← [[metodo-del-potenziale|Metodo del potenziale]] · [[lezioni|Indice]] · [[lezione-18-dizionari|Lezione 18: introduzione e riepilogo]] →
<!-- nav:fine -->
