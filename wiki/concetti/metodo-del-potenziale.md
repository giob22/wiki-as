---
tipo: concetto
importanza_esame: alta
prerequisiti: ["analisi-ammortizzata", "metodo-dell-accantonamento"]
fonti_pdf: ["17 - Analisi ammortizzata.pdf#page=22", "17 - Analisi ammortizzata.pdf#page=23", "17 - Analisi ammortizzata.pdf#page=24", "17 - Analisi ammortizzata.pdf#page=25", "17 - Analisi ammortizzata.pdf#page=26", "17 - Analisi ammortizzata.pdf#page=27", "17 - Analisi ammortizzata.pdf#page=28", "17 - Analisi ammortizzata.pdf#page=47"]
---

# Metodo del potenziale

Notazione: $c_i$ costo reale della $i$-esima operazione, $\hat c_i$ costo ammortizzato, $S(n) = \sum_{i=1}^n c_i$ costo totale reale ([[analisi-ammortizzata]], riquadro ⚠️).

## Definizione · [[17 - Analisi ammortizzata.pdf#page=22|p. 22]]

Si pensa al credito complessivo come a una **funzione dello stato**, senza dover memorizzare monete.

- $D_0$ è lo stato iniziale della struttura dati, $D_i$ lo stato **dopo** la $i$-esima operazione.
- Il **potenziale** è una funzione $\Phi$ che assegna un numero reale $\Phi(D)$ a ogni stato $D$.
- **Costo ammortizzato** dell'operazione $i$:

$$
\hat c_i \;=\; c_i + \Phi(D_i) - \Phi(D_{i-1})
$$

Se il potenziale **cresce** ($\Phi(D_i) > \Phi(D_{i-1})$), l'operazione paga **di più** del suo costo reale; se **diminuisce**, **consuma il credito** accumulato e paga di meno. **Non è una quantità misurata durante l'esecuzione**: serve solo alla dimostrazione (nessun campo extra nella struttura).

## Formule · [[17 - Analisi ammortizzata.pdf#page=24|p. 24]], [[17 - Analisi ammortizzata.pdf#page=25|25]]

> 🧮 Formula chiave — somma telescopica: $\displaystyle\sum_{i=1}^{n} \hat c_i = \sum_{i=1}^{n} c_i + \Phi(D_n) - \Phi(D_0)$
> 🧮 Condizione: $\Phi(D_n) \ge \Phi(D_0)$ per ogni $n$ ⇒ $\displaystyle S(n) = \sum c_i \le \sum \hat c_i$

### Derivazione — La somma telescopica · [[17 - Analisi ammortizzata.pdf#page=24|p. 24]]
**Fonte:** slide (tre operazioni consecutive, poi $n$)
**Si parte da:** la definizione di $\hat c_i$, scritta per le prime tre operazioni

$$
\begin{aligned}
\hat c_1 &= c_1 + \Phi(D_1) - \Phi(D_0) \\
\hat c_2 &= c_2 + \Phi(D_2) - \Phi(D_1) \\
\hat c_3 &= c_3 + \Phi(D_3) - \Phi(D_2) \\
\hat c_1 + \hat c_2 + \hat c_3 &= c_1 + c_2 + c_3 + \Phi(D_3) - \Phi(D_0) && \Phi(D_1) \text{ e } \Phi(D_2) \text{ compaiono una volta con } {+} \text{ e una con } {-}
\end{aligned}
$$

In generale ogni $\Phi(D_i)$ con $0 < i < n$ entra una volta con $+$ (in $\hat c_i$) e una volta con $-$ (in $\hat c_{i+1}$): si **cancella**. Restano solo gli estremi:

$$
\sum_{i=1}^{n} \hat c_i = \sum_{i=1}^{n} c_i + \Phi(D_n) - \Phi(D_0)
$$

### Derivazione — Quando le tariffe coprono i costi · [[17 - Analisi ammortizzata.pdf#page=25|p. 25]]
**Fonte:** slide («il potenziale finale non deve essere inferiore a quello iniziale»)

$$
\begin{aligned}
S(n) &= \sum_{i=1}^{n} c_i = \sum_{i=1}^{n} \hat c_i - \bigl(\Phi(D_n) - \Phi(D_0)\bigr) && \text{dalla somma telescopica} \\
&\le \sum_{i=1}^{n} \hat c_i && \text{se } \Phi(D_n) \ge \Phi(D_0)
\end{aligned}
$$

**Scelta semplice:** si inizia con **potenziale zero** ($\Phi(D_0) = 0$) e lo si mantiene **non negativo** dopo ogni operazione ($\Phi(D_i) \ge 0$): allora $\Phi(D_n) \ge 0 = \Phi(D_0)$ per ogni $n$.
**Se lo stato iniziale ha potenziale positivo** va aggiunto al limite: $S(n) \le \sum \hat c_i + \Phi(D_0)$ (dalla stessa formula, ignorando $\Phi(D_n) \ge 0$).

## Spiegazione · [[17 - Analisi ammortizzata.pdf#page=23|p. 23]], [[17 - Analisi ammortizzata.pdf#page=26|26]], [[17 - Analisi ammortizzata.pdf#page=27|27]]

### Esempio 1 — Pila con Multi-Pop · [[17 - Analisi ammortizzata.pdf#page=23|p. 23]], [[17 - Analisi ammortizzata.pdf#page=26|26]]

Si sceglie $\Phi(D)$ = **numero di elementi nella pila**. Allora $\Phi(D_0) = 0$ (pila vuota) e $\Phi \ge 0$ sempre: la condizione è soddisfatta. Il potenziale cresce con le `PUSH` e diminuisce con le `MULTIPOP`; è un **valore dello stato**, non un costo aggiuntivo reale.

| Operazione | Costo reale $c$ | $\Delta\Phi$ | Costo ammortizzato $\hat c = c + \Delta\Phi$ |
|---|---|---|---|
| `PUSH` | 1 | $+1$ | $1 + 1 = 2$ |
| `POP` (non vuota) | 1 | $-1$ | $1 - 1 = 0$ |
| `MULTIPOP` di $m$ elementi | $m$ | $-m$ | $m - m = 0$ |

Sono **le stesse tariffe dell'accantonamento**: il potenziale ($\Phi$ = numero di monete) è il credito visto come funzione dello stato. Ogni $\hat c_i \le 2$, quindi $S(n) \le \sum \hat c_i \le 2n$: costo totale $O(n)$.

### Esempio 2 — Contatore binario · [[17 - Analisi ammortizzata.pdf#page=27|p. 27]]

Si sceglie $\Phi(D_i) = b_i$ = **numero di bit a 1** dopo l'$i$-esimo incremento ($b_0 = 0$ da `0000`). Ogni reset riduce il potenziale di 1.

| Incremento | Costo reale $c$ | $\Delta\Phi$ | Costo ammortizzato |
|---|---|---|---|
| `0111 → 1000` | 4 | $1 - 3 = -2$ | $4 - 2 = 2$ |
| `1111 → 0000` | 4 | $0 - 4 = -4$ | $4 - 4 = 0$ |

#### Derivazione — Costo ammortizzato $\hat c = 2s \le 2$ · [[17 - Analisi ammortizzata.pdf#page=27|p. 27]]
**Fonte:** slide (caso generale: «$t$ bit resettati e $s$ bit impostati, $s$ vale 0 oppure 1»)
**Si parte da:** l'$i$-esimo incremento resetta $t_i$ bit (da 1 a 0) e imposta $s_i \in \{0, 1\}$ bit (da 0 a 1); ogni inversione costa 1 ([[contatore-binario]])

$$
\begin{aligned}
c_i &= t_i + s_i && \text{reset} + \text{set} \\
b_i - b_{i-1} &= s_i - t_i && \text{i bit a 1 diminuiscono di } t_i \text{ e aumentano di } s_i \\
\hat c_i &= c_i + \Phi(D_i) - \Phi(D_{i-1}) = (t_i + s_i) + (s_i - t_i) && \text{definizione} \\
&= 2 s_i \le 2 && \text{i reset si cancellano: } s_i \le 1
\end{aligned}
$$

Il costo dei reset **si cancella**; il costo ammortizzato è **costante**. Poiché $\Phi(D_0) = 0$ e $\Phi \ge 0$: $S(n) \le \sum \hat c_i \le 2n$.
**Sanity check:** `0111 → 1000`: $t = 3$, $s = 1$, $\hat c = 2$ ✓; `1111 → 0000`: $t = 4$, $s = 0$, $\hat c = 0$ ✓ (slide); [[analisi_ammortizzata.py]] verifica 8 incrementi da `0000`: ogni $\hat c_i = 2$, $S(8) = 15 \le 16$.

#### Derivazione — Contatore con stato iniziale arbitrario · [[17 - Analisi ammortizzata.pdf#page=47|p. 47]] (appendice)
**Fonte:** slide («iniziali $b_0$ bit a 1, alla fine $b_n$; se $k = O(n)$ il costo è $O(n)$»)
**Si parte da:** la formula con potenziale iniziale **non nullo**, $\Phi(D_0) = b_0$

$$
\begin{aligned}
S(n) &= \sum_{i=1}^{n} \hat c_i - \Phi(D_n) + \Phi(D_0) && \text{somma telescopica, riscritta} \\
&\le 2n - b_n + b_0 && \hat c_i \le 2 \\
&\le 2n + b_0 \le 2n + k && b_n \ge 0 \text{ e } b_0 \le k
\end{aligned}
$$

Se $k = O(n)$ (il contatore non ha più bit del numero di incrementi, ordine di grandezza) allora $S(n) = O(n)$ **indipendentemente dal valore iniziale**. Se $n$ è piccolo rispetto a $k$ il costo iniziale può pesare: un incremento da `11…1` costa $k$.
**Sanity check:** [[analisi_ammortizzata.py]]: per contatori a 8 bit con $b_0 = 1, \dots, 5$ bit a uno e $n = 3, 50$ incrementi, $S(n) \le 2n + b_0$ sempre (per esempio $b_0 = 4$, $n = 50$: $S = 100 \le 104$).

## Perché importa · [[17 - Analisi ammortizzata.pdf#page=22|p. 22]], [[17 - Analisi ammortizzata.pdf#page=28|28]]

È il metodo più **potente** e il solo che regge per strutture complesse come lo [[analisi-ammortizzata-degli-splay-tree|splay tree]], dove le «monete» non hanno un posto ovvio: si sceglie una funzione dell'intera forma dell'albero ($\Phi = \sum \log_2 d(x)$) e si dimostra il limite sui singoli passi. La difficoltà si sposta nella **scelta di $\Phi$**: deve crescere poco con le operazioni economiche e calare molto con quelle costose.

### Recap: tre strumenti, stesso risultato · [[17 - Analisi ammortizzata.pdf#page=28|p. 28]]

| Metodo | Come si dimostra il limite |
|---|---|
| Aggregazione | Contiamo direttamente il costo totale |
| Accantonamento | Scegliamo tariffe e dimostriamo che il credito non è mai negativo |
| Potenziale | Misuriamo lo stato e sfruttiamo la variazione di potenziale |

Tutti e tre hanno dato lo stesso limite: **$O(1)$ ammortizzato** per pila e contatore.

## Connessioni

- [[metodo-dell-accantonamento]]: $\Phi$ = credito complessivo. [[metodo-dell-aggregazione]]: il conteggio globale.
- [[analisi-ammortizzata-degli-splay-tree]]: applicazione complessa.
- [[pila-con-multipop]], [[contatore-binario]].

## Fonti

[[lezione-17-analisi-ammortizzata]]

_Aggiornato: 2026-12-03 — ingest 17 - Analisi ammortizzata.pdf_

<!-- nav:inizio -->
---
**Lezione 17 · pagina 7 di 8** · ← [[metodo-dell-accantonamento|Metodo dell'accantonamento (o dei crediti)]] · [[lezioni|Indice]] · [[analisi-ammortizzata-degli-splay-tree|Analisi ammortizzata degli splay tree]] →
<!-- nav:fine -->
