---
tipo: concetto
importanza_esame: media
prerequisiti: ["algoritmo-e-problema", "pseudocodice"]
fonti_pdf: ["16 - Algoritmi paralleli.pdf#page=2", "16 - Algoritmi paralleli.pdf#page=3", "16 - Algoritmi paralleli.pdf#page=4", "16 - Algoritmi paralleli.pdf#page=5", "16 - Algoritmi paralleli.pdf#page=7", "16 - Algoritmi paralleli.pdf#page=9", "16 - Algoritmi paralleli.pdf#page=14"]
---

# Multithreading dinamico (spawn, sync, parallel)

## Definizione · [[16 - Algoritmi paralleli.pdf#page=2|p. 2]]–[[16 - Algoritmi paralleli.pdf#page=4|4]]

Un algoritmo è **seriale** se è pensato per un computer con **un solo processore**, che esegue **un'istruzione alla volta**: sono tutti gli algoritmi visti finora. Un algoritmo è **parallelo** se è pensato per un computer **multi-processore**, che può eseguire **più istruzioni contemporaneamente**. Le macchine parallele sono ormai ovunque:
- computer multi-processore o multi-core (a **memoria condivisa**);
- cluster di computer collegati da una rete di interconnessione;
- supercomputer.

Nei sistemi a **memoria distribuita** i processi possono comunicare solo **scambiandosi messaggi**. Il corso considera solo i sistemi a **memoria condivisa**: tutti i flussi di esecuzione vedono le stesse variabili. Il modo per sfruttare più processori è suddividere l'elaborazione tra più **thread** (flussi di esecuzione) che operano in parallelo. I thread possono anche **alternarsi su un singolo processore**: il parallelismo del programma (quante cose *potrebbero* andare insieme) è una proprietà logica, distinta dal parallelismo effettivo dell'hardware.

Per programmare i thread esistono due modelli:

| Modello | Chi gestisce i thread | Esempio |
|---|---|---|
| **Threading statico** | il programmatore crea e distrugge i thread e gestisce la comunicazione fra thread | `std::thread` di C++11 |
| **Multithreading dinamico** | il programmatore **indica solo quali operazioni parallelizzare**; una *piattaforma concorrente* bilancia automaticamente il carico fra i thread | OpenMP (libreria di runtime) |

## Spiegazione · [[16 - Algoritmi paralleli.pdf#page=5|p. 5]]–[[16 - Algoritmi paralleli.pdf#page=9|9]]

### Threading statico: un esempio in C++11 · [[16 - Algoritmi paralleli.pdf#page=5|p. 5]]–[[16 - Algoritmi paralleli.pdf#page=6|6]]

```cpp
#include <iostream>
#include <thread>
#include <chrono>
void foo() { std::this_thread::sleep_for(std::chrono::seconds(1)); }   // simulate expensive operation
void bar() { std::this_thread::sleep_for(std::chrono::seconds(1)); }   // simulate expensive operation
int main() {
    std::cout << "starting first helper...\n";
    std::thread helper1(foo);
    std::cout << "starting second helper...\n";
    std::thread helper2(bar);
    std::cout << "waiting for helpers to finish..." << std::endl;
    helper1.join();
    helper2.join();
    std::cout << "done!\n";
}
```

*(Il codice della slide è riformattato su meno righe; le istruzioni sono identiche.)* Cosa succede:
1. `std::thread helper1(foo)` **crea** un thread che comincia subito a eseguire `foo`, e il thread principale prosegue senza aspettare; lo stesso per `helper2` e `bar`;
2. `foo` e `bar` dormono 1 secondo ciascuna (simulano un'operazione costosa): essendo in parallelo, il tempo totale è circa **1 s e non 2 s**;
3. `join()` **blocca** il thread principale finché il thread indicato non è terminato: senza i due `join` il programma potrebbe stampare «done!» e uscire mentre i thread lavorano.

Il difetto del modello è nell'enunciato stesso: **creare, distruggere e sincronizzare** i thread è compito del programmatore, e sbagliare significa avere programmi scorretti o lenti.

### Multithreading dinamico: un ciclo parallelo in OpenMP · [[16 - Algoritmi paralleli.pdf#page=7|p. 7]]–[[16 - Algoritmi paralleli.pdf#page=8|8]]

```c
void simple(int n, float *a, float *b)
{
    int i;
    #pragma omp parallel for
    for (i = 1; i < n; i++)      /* i is private by default */
        b[i] = (a[i] + a[i-1]) / 2.0;
}
```

La direttiva `#pragma omp parallel for` dice al runtime che le iterazioni del ciclo **possono** essere eseguite in parallelo; come distribuirle fra i thread lo decide la piattaforma. `i` è *privata* (ogni thread ha la propria copia). Qui il parallelismo è lecito perché le iterazioni sono **indipendenti**: l'iterazione $i$ scrive solo `b[i]` e legge `a[i]`, `a[i-1]` che nessuno modifica.

> 🧩 Derivazione mia: se invece l'iterazione $i$ leggesse `b[i-1]` scritto dall'iterazione precedente, le iterazioni non sarebbero indipendenti e parallelizzarle darebbe risultati scorretti (*data race*). Le slide non lo dicono: è la condizione implicita perché `parallel for` sia corretto.

### Perché il corso usa il modello dinamico · [[16 - Algoritmi paralleli.pdf#page=9|p. 9]]

Il corso **assume il multithreading dinamico**, per quattro ragioni date nella slide:
1. è una **semplice estensione** del modello di programmazione seriale;
2. **eliminando i costrutti o le direttive** di parallelizzazione (per esempio `#pragma`) si ottiene un **programma seriale funzionante**;
3. permette di **quantificare il parallelismo** con i concetti di *lavoro* e *durata* → [[lavoro-durata-parallelismo]];
4. è facile da implementare con piattaforme concorrenti.

```c
/* versione parallela */                    /* versione seriale */
#pragma omp parallel for                    for (int i = 0; i < n; i++)
for (int i = 0; i < n; i++)                     C[i] = A[i] + B[i];
    C[i] = A[i] + B[i];
```

La somma di due vettori è il caso più semplice: nessuna dipendenza fra le iterazioni, quindi tutte possono andare in parallelo.

### Le parole chiave dello pseudocodice: `spawn`, `sync`, `parallel` · [[16 - Algoritmi paralleli.pdf#page=14|p. 14]]

Lo pseudocodice del corso aggiunge tre parole chiave della concorrenza:
- **`spawn`** davanti a una chiamata: la procedura *madre* può generare la procedura *figlia* **e continuare la propria esecuzione** senza aspettarla;
- **`sync`**: la madre deve **aspettare che siano terminate tutte le figlie** generate prima di procedere;
- **`parallel`**: la slide lo elenca fra le parole chiave ma **non lo spiega né lo usa** negli pseudocodici della lezione. 🧩 Per analogia con `#pragma omp parallel for` si intende un ciclo `for` le cui iterazioni possono andare in parallelo.

`spawn` non *ordina* il parallelismo, lo **permette**: è lo **scheduler** (parte della piattaforma concorrente) a decidere quali procedure eseguire contemporaneamente, assegnandole ai processori disponibili. Per questo lo pseudocodice non dice mai «su quale processore»: il programma descrive solo *quali parti sono logicamente indipendenti*; l'analisi ([[dag-di-calcolo]], [[lavoro-durata-parallelismo]]) dice poi quanto parallelismo contengono.

> 💡 Connessione: togliere `spawn` e `sync` da [[p-fib]] restituisce [[fibonacci-ricorsivo]]; togliere `spawn` e `sync` da [[merge-sort-parallelo]] restituisce [[merge-sort]]. Questa proprietà (*elisione seriale*) è ciò che rende corretta l'analisi di lavoro e durata.

## Perché importa · [[16 - Algoritmi paralleli.pdf#page=2|p. 2]]

Le CPU moderne non diventano più veloci aumentando la frequenza ma aumentando il numero di core: un algoritmo che non espone parallelismo non ne trae vantaggio. Il corso non insegna a programmare thread: insegna a **progettare gli algoritmi in modo che il parallelismo esista** e a **misurarlo** con strumenti indipendenti dalla macchina.

## Connessioni

- [[dag-di-calcolo]]: il grafo che rappresenta le dipendenze fra le parti di un programma multithread.
- [[lavoro-durata-parallelismo]]: come si misura il parallelismo.
- Esempi: [[fibonacci-ricorsivo]] → [[p-fib]]; [[merge-sort-parallelo]], [[p-merge]], [[p-merge-sort]].

## Fonti

[[lezione-16-algoritmi-paralleli]]

_Aggiornato: 2026-12-03 — ingest 16 - Algoritmi paralleli.pdf_

<!-- nav:inizio -->
---
**Lezione 16 · pagina 2 di 10** · ← [[lezione-16-algoritmi-paralleli|Lezione 16: introduzione e riepilogo]] · [[lezioni|Indice]] · [[fibonacci-ricorsivo|Fibonacci ricorsivo (FIB)]] →
<!-- nav:fine -->
