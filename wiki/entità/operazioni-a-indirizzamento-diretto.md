---
tipo: entità
categoria: algoritmo
fonti_pdf: ["18 - Dizionari.pdf#page=13", "18 - Dizionari.pdf#page=14"]
---

# Operazioni a indirizzamento diretto

## Problema risolto · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]]

Dati la tabella $T$ e una chiave valida $k$ per SEARCH oppure un record $x$ con chiave valida per INSERT e DELETE, si legge, occupa o libera lo slot della chiave. DELETE riceve un record presente. INSERT aggiunge un record di chiave libera nel contratto a chiavi distinte.

## Idea · [[18 - Dizionari.pdf#page=13|p. 13]]

La chiave è l'indice della cella, quindi ciascuna operazione usa un solo accesso a $T$.

## Pseudocodice · [[18 - Dizionari.pdf#page=14|p. 14]]

```text
Direct-Address-Search(T, k)
    return T[k]

Direct-Address-Insert(T, x)
    T[key[x]] ← x

Direct-Address-Delete(T, x)
    T[key[x]] ← NIL
```

## Esempio di esecuzione · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]]

![[animazione-operazioni-a-indirizzamento-diretto.svg]]

> 🧩 L'animazione parte dalla tabella delle slide e mostra la ricerca del record 5, l'inserimento del record 4 e l'eliminazione del record 5 ([[genera_animazioni.py]]).

| Passo | Cella | Risultato o aggiornamento |
|---|---|---|
| SEARCH(5) | $T[5]$ | Restituisce $x_5$. |
| INSERT($x_4$) | $T[4]$ | Passa da NIL a $x_4$. |
| DELETE($x_5$) | $T[5]$ | Passa da $x_5$ a NIL. |
| SEARCH(5) | $T[5]$ | Restituisce NIL. |

## Correttezza · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]]

🧩 Si parte dall'invariante $T[k]=x_k$ esattamente per le chiavi presenti, e NIL altrove. SEARCH legge la cella e restituisce perciò il risultato richiesto senza cambiare la tabella. INSERT cambia solo la cella della nuova chiave, che passa da NIL al riferimento. DELETE cambia solo la cella della chiave rimossa, che passa dal riferimento a NIL. L'invariante vale ancora dopo ciascuna operazione.

## Complessità · [[18 - Dizionari.pdf#page=14|p. 14]]

🧩 Nel modello RAM, con chiavi valide e costo unitario per accesso a un campo o a una cella:

| Operazione | Accesso alla chiave di $x$ | Letture di $T$ | Scritture su $T$ |
|---|---:|---:|---:|
| SEARCH | 0 | 1 | 0 |
| INSERT | 1 | 0 | 1 |
| DELETE | 1 | 0 | 1 |

Contando questi accessi, il costo è tra 1 e 2 per ogni chiamata. Anche includendo il ritorno o il calcolo dell'indirizzo, il costo è $\Theta(1)$ nel migliore e nel peggiore caso. Una media su qualsiasi distribuzione di chiamate valide resta costante. Lo spazio ausiliario per chiamata è $\Theta(1)$.

## Connessioni · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]]

- [[tabella-a-indirizzamento-diretto]] descrive l'invariante e il costo della rappresentazione.

## Fonti · [[18 - Dizionari.pdf#page=13|p. 13]], [[18 - Dizionari.pdf#page=14|p. 14]]

- [[lezione-18-dizionari]]

<!-- nav:inizio -->
---
**Lezione 18 · pagina 5 di 5** · ← [[tabella-a-indirizzamento-diretto|Tabella a indirizzamento diretto]] · [[lezioni|Indice]] · fine del libro →
<!-- nav:fine -->
