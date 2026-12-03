---
tipo: concetto
importanza_esame: alta
prerequisiti: ["analisi-ammortizzata", "metodo-dell-aggregazione"]
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=17", "17 - Analisi ammortizzata.pdf#page=18", "17 - Analisi ammortizzata.pdf#page=19", "17 - Analisi ammortizzata.pdf#page=20", "17 - Analisi ammortizzata.pdf#page=21"]
---

# Metodo dell'accantonamento (o dei crediti)

Notazione: $c_i$ costo reale della $i$-esima operazione, $\hat c_i$ la sua **tariffa** (costo ammortizzato), $S(n) = \sum c_i$ ([[analisi-ammortizzata]], riquadro ⚠️).

## Definizione · [[17 - Analisi ammortizzata.pdf#page=17|p. 17]]

Con l'aggregazione abbiamo **contato direttamente** i costi. Ora **si fa pagare in anticipo** gli eventi futuri:
- a ogni operazione si assegna una **tariffa ammortizzata** $\hat c_i$, che **può differire** dal costo reale $c_i$;
- se si paga **più** del costo reale ($\hat c_i > c_i$) si **accumula credito**; se si paga **meno** ($\hat c_i < c_i$) si **usa il credito** già accumulato;
- il **credito non deve mai essere negativo**.

Così le tariffe totali coprono sempre i costi reali:

$$
\text{credito dopo } n \text{ operazioni} = \sum_{i=1}^{n} \hat c_i - \sum_{i=1}^{n} c_i \ge 0 \quad\Longrightarrow\quad S(n) = \sum_{i=1}^{n} c_i \le \sum_{i=1}^{n} \hat c_i
$$

Se ogni tariffa è al più $K$, allora $S(n) \le K\,n$ e il costo ammortizzato è $O(1)$.

## Spiegazione · [[17 - Analisi ammortizzata.pdf#page=18|p. 18]]–[[17 - Analisi ammortizzata.pdf#page=21|21]]

L'idea è quella di un **salvadanaio**: le operazioni economiche versano un po' più del loro costo; le operazioni costose prelevano. Il credito è tenuto «sugli elementi» o «sui bit» della struttura, in modo che sia chiaro *chi* pagherà *cosa*.

### Esempio 1 — Pila con Multi-Pop · [[17 - Analisi ammortizzata.pdf#page=18|p. 18]]–[[17 - Analisi ammortizzata.pdf#page=20|20]]

| Operazione | Costo reale | Tariffa |
|---|---|---|
| `PUSH` | 1 | **2** |
| `POP` (pila non vuota) | 1 | **0** |
| `MULTIPOP` | $\min(k, s)$ | **0** |

Ogni `PUSH` paga **due monete**: una per l'inserimento, una per la **futura rimozione**. Invariante dell'accantonamento: **ogni elemento presente nella pila conserva esattamente una moneta**. Una rimozione (di `POP` o di `MULTIPOP`) usa la moneta dell'elemento rimosso: per questo può avere tariffa 0, anche quando rimuove molti elementi.

Esempio (slide p. 19): `PUSH A`, `PUSH B`, `PUSH C`, `MULTIPOP(3)`:

| Operazione | Tariffa | Costo reale | Monete in pila dopo | Credito cumulato |
|---|---|---|---|---|
| `PUSH A` | 2 | 1 | 1 (su A) | $2 - 1 = 1$ |
| `PUSH B` | 2 | 1 | 2 | 2 |
| `PUSH C` | 2 | 1 | 3 | 3 |
| `MULTIPOP(3)` | 0 | 3 | 0 | $3 - 3 = 0$ |

Tariffe totali $2 + 2 + 2 + 0 = 6$, costi reali $1 + 1 + 1 + 3 = 6$, credito finale 0: il credito non diventa mai negativo.

#### Derivazione — $S(n) \le 2n$ con le monete · [[17 - Analisi ammortizzata.pdf#page=18|p. 18]], [[17 - Analisi ammortizzata.pdf#page=20|20]]
**Fonte:** slide (risultato: ogni `PUSH` paga 2, ogni rimozione paga 0; credito mai negativo)
**Si parte da:** l'invariante «numero di monete = numero di elementi nella pila»

$$
\begin{aligned}
\text{credito}_i &= \text{credito}_{i-1} + \hat c_i - c_i && \text{per definizione} \\
&= \text{credito}_{i-1} + 2 - 1 = \text{credito}_{i-1} + 1 && \text{se l'operazione } i \text{ è una PUSH} \\
&= \text{credito}_{i-1} + 0 - m && \text{se rimuove } m \text{ elementi (POP: } m = 1\text{)} \\
\end{aligned}
$$

- Dopo una `PUSH` il credito aumenta di 1 e anche gli elementi in pila aumentano di 1: l'invariante si conserva.
- Dopo una rimozione di $m$ elementi il credito diminuisce di $m$ e gli elementi in pila diminuiscono di $m$: l'invariante si conserva.
- Quindi credito = numero di elementi $\ge 0$ **sempre**; le monete già depositate pagano ogni rimozione.

$$
S(n) \le \sum_{i=1}^{n} \hat c_i \le 2 \cdot (\text{numero di PUSH}) \le 2n
$$

**Sanity check:** [[analisi_ammortizzata.py]] controlla su 5000 operazioni casuali che il credito, calcolato come $\sum(\hat c_i - c_i)$, coincida con il numero di elementi della pila e non sia mai negativo.
**Ipotesi:** pila inizialmente vuota (credito iniziale 0). Il costo fisso per chiamata si somma alla tariffa senza cambiare l'ordine.

### Esempio 2 — Contatore binario · [[17 - Analisi ammortizzata.pdf#page=21|p. 21]]

In ogni istante **ogni bit pari a uno ha una moneta associata**. Gli eventi elementari sono due:

| Evento | Costo reale | Tariffa |
|---|---|---|
| **Set** ($0 \to 1$) | 1 | **2** |
| **Reset** ($1 \to 0$) | 1 | **0** |

Un set paga 2: uno per il set stesso, uno per il futuro reset di quel bit (la moneta resta sul bit). Un reset usa la moneta del bit che azzera: tariffa 0.

Esempio `0111 → 1000`: **tre reset** (pagati con le monete dei tre bit) e **un set** (tariffa 2). Costo reale $3 + 1 = 4$, tariffa totale $0 + 0 + 0 + 2 = 2$: le monete accumulate dagli incrementi precedenti coprono la differenza.

#### Derivazione — Tariffa di un incremento $\le 2$ · [[17 - Analisi ammortizzata.pdf#page=21|p. 21]]
**Fonte:** slide (affermazione: «ogni incremento imposta al più un bit a 1; la tariffa è quindi al più 2, anche in caso di overflow»)
**Si parte da:** `INCREMENT` ([[contatore-binario]]) esegue $t$ reset (ciclo `while`) e poi **al più un set** (riga finale, solo se $i < k$)

$$
\begin{aligned}
\hat c &= 0 \cdot t + 2 \cdot s && \text{reset gratis, set a tariffa 2} \\
&\le 2 && s \in \{0, 1\}
\end{aligned}
$$

- Senza overflow: $s = 1$, tariffa 2.
- Con overflow (`1111 → 0000`): $s = 0$ (il contatore azzera tutto), tariffa 0.

Il credito (= numero di bit a 1) non è mai negativo e quindi $S(n) \le \sum \hat c_i \le 2n$, come con l'aggregazione.

## Perché importa · [[17 - Analisi ammortizzata.pdf#page=17|p. 17]]

L'accantonamento permette tariffe **diverse per operazioni diverse** (PUSH 2, POP 0) e rende esplicito *chi paga*: la rimozione è prepagata dall'inserimento. È l'idea che il metodo del potenziale generalizza.

## Connessioni

- [[metodo-del-potenziale]]: il credito è una funzione dello stato $\Phi$ invece che monete memorizzate.
- [[metodo-dell-aggregazione]]: stesso risultato, conteggio globale.
- [[pila-con-multipop]], [[contatore-binario]].

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 6 di 8** · ← [[contatore-binario|Contatore binario (INCREMENT)]] · [[lezioni|Indice]] · [[metodo-del-potenziale|Metodo del potenziale]] →
<!-- nav:fine -->
