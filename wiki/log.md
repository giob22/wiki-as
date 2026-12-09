# Log — Algoritmi e Strutture Dati

Formato entry: `## [YYYY-MM-DD] <operazione> | <dettaglio>`
Filtra ultimi 10: `grep "^## " wiki/log.md | tail -10`

---

## [2026-09-26] setup | Wiki as inizializzato
- struttura, `.obsidian` (temi, plugin, snippet) e CLAUDE.md ricavati da wiki-asi, adattati al corso: analisi di complessità, ricorrenze, invarianti, convenzioni per lo pseudocodice, cartella `output/codice/` per le verifiche eseguibili
- 7 PDF copiati in raw/ (00–05 e a1)

## [2026-09-26] ingest | Presentazione del corso (00-Presentazione.pdf) | pagine coperte: 1-8
- fonte: [[presentazione-del-corso]]; dati del corso e modalità d'esame (p. 4, trascritta dall'immagine) riportati anche in CLAUDE.md e overview

## [2026-09-26] ingest | Introduzione — concetti fondamentali (01-Introduzione.pdf) | pagine coperte: 1-60
- fonte: [[lezione-01-introduzione]]
- concetti creati (5): algoritmo-e-problema, efficienza-degli-algoritmi, metodi-euristici, ricerca-combinatoria, ricerca-di-controesempi (gli ultimi tre completati con la L03)
- entità create (10): ordinamento, robot-tour-optimization, movie-scheduling, nearest-neighbor, closest-pair, optimal-tsp, earliest-job-first, shortest-job-first, exhaustive-scheduling, optimal-scheduling
- esercizi: stima-dei-tempi-di-esecuzione (tabella vuota di p. 12 svolta), controesempi-per-euristiche
- verifiche eseguibili: tempi_crescita.py, controesempi_euristiche.py (NN 84 contro ottimo 64; ClosestPair 7.287 contro 6.240 con qualunque regola a parità; controesempi minimi per EJF e SJF; OptimalScheduling = esaustivo su tutte le istanze piccole)
- derivazioni espanse: 1000 s / 0.02 s (log in base 2), traccia NN, traccia ClosestPair, n! e 2^n, 20! in anni, 1000!, 2^100, dimostrazione per scambio di OptimalScheduling (🧩)
- note: coordinate di p. 28 lette dal grafico; refusi «earlest», «mutally»

## [2026-09-26] ingest | Notazione asintotica (02-Notazione asintotica.pdf) | pagine coperte: 1-38
- fonte: [[lezione-02-notazione-asintotica]]
- concetti creati (6): modello-ram, tempo-di-esecuzione, casi-di-complessita, notazione-asintotica, regole-di-calcolo-asintotico, dominanza-asintotica
- esercizi: dimostrazioni-notazione-asintotica, analisi-del-costo-riga-per-riga (Base, Base2)
- derivazioni espanse: costanti c e n0 per tutti gli esempi su 3n²−100n+6 (n0 = 300 per O(n³), n0 = 10⁴ per Ω(n²) con verifica a 9999), proprietà transitiva/riflessiva/simmetrica/trasposta, somma/differenza (esempi 5n² e 500n²), prodotto, limiti di dominanza, razzo contro vela, tabella di p. 36 ricalcolata
- grafici: genera_grafici_as.py (big-oh esempio, rapporto Θ, crescita funzioni, razzo/vela)
- refusi/note: C1/C2 scambiati tra p. 16 e p. 18; «anti-simmetrica» = simmetria trasposta; arrotondamenti a p. 36

## [2026-09-26] ingest | Analisi di correttezza e di complessità (03-Analisi di algoritmi.pdf) | pagine coperte: 1-34
- fonte: [[lezione-03-analisi-di-algoritmi]]
- concetti creati (6): paradigmi-di-progettazione, divide-et-impera, iterazione-e-ricorsione, invariante-di-ciclo, correttezza-per-induzione, equazioni-di-ricorrenza (+ completati ricerca-combinatoria, metodi-euristici, ricerca-di-controesempi)
- entità create (2): somma-iterativa, somma-ricorsiva
- esercizi: analisi-del-costo-riga-per-riga, risoluzione-ricorrenze, dimostrazioni-di-correttezza
- verifiche eseguibili: somma_primi_n.py (2n+4 passi, invariante con assert, T(n) = n+1 con c = 1, profondità n+1)
- derivazioni espanse: invariante con funzione variante, induzione con n(n+1)/2, srotolamento con verifica della forma generale, complessità spaziale Θ(1) contro Θ(n) (domanda lasciata aperta dalle slide)
- refusi: p. 17 «i = 0» → i = 1; p. 5 punto copiato da divide et impera

## [2026-09-26] ingest | Strutture dati elementari (04-Strutture dati elementari.pdf) | pagine coperte: 1-30
- fonte: [[lezione-04-strutture-dati-elementari]]
- concetti creati (2): tipo-di-dato-astratto, strutture-contigue-e-collegate
- entità create (5): array, array-dinamico, lista-concatenata, pila, coda
- esercizi: tracce-pila-e-coda (Figure 10.1 e 10.2)
- verifiche eseguibili: strutture_elementari.py (raddoppi = ⌈lg n⌉, copie ≤ 2n, tracce pila e coda coincidenti con le figure)
- derivazioni espanse: ⌈lg n⌉, M ≤ 2n con serie Σ i xⁱ, conteggio esatto 2^k − 1, accesso Θ(1) all'array, pseudocodice di lista/pila/coda nelle convenzioni del corso (📚 Cormen § 10.1–10.2)
- osservazione: con item_ahead di p. 19 cancellare la testa costa Θ(n), non Θ(1)

## [2026-09-26] ingest | Convenzioni per lo pseudocodice (a1-indicazioni_psuedocodice.pdf) | pagine coperte: 1-4
- fonte: [[convenzioni-per-lo-pseudocodice]]; concetto [[pseudocodice]]; regole riportate anche in CLAUDE.md

## [2026-09-26] revisione | copertura totale degli ingest del giorno
- tutte le 174 pagine dei 6 PDF ingeriti sono citate con link `[[file.pdf#page=N]]`; nessun link rotto; nessuna pagina orfana; 29 figure in raw/assets tutte incorporate; 5 grafici SVG
- 05-Insertion sort.pdf escluso dall'ingest su indicazione dell'utente (da fare)
- lezioni.md: lezioni 00–04 + a1 con percorso di lettura e argomenti in ordine di PDF

## [2026-09-26] lint | link orfani e non risolti su tutto il vault
- controllati tutti i file del vault (note, PDF, figure, SVG, script), esclusi i link nei blocchi di codice
- corretti 10 file senza link in entrata: CLAUDE.md, index, log (ora collegati da index/overview/lezioni), 05-Insertion sort.pdf (collegato da lezioni e overview), 5 script Python (citazioni `output/...` trasformate in link `[[nome.py]]` in 25 pagine + sezione in index), cache `__pycache__` eliminata e aggiunta a .gitignore
- corretto 1 link non risolto nel log (segnaposto `[[file.pdf#page=N]]` messo in codice)
- esito: 0 file orfani, 0 link non risolti; copertura delle 174 pagine PDF invariata

## [2026-09-26] riorganizzazione | lezioni.md
- ogni pagina wiki linkata una sola volta in tutto il file, nell'ordine di prima comparsa nelle slide, con le slide coperte accanto al link
- eliminati gli elenchi slide-per-slide con link ripetuti; pagine riprese in lezioni successive indicate in corsivo senza link
- aggiunto «ordine consigliato» per L01, L02, L03 (teoria prima degli esempi della somma) e L04 (confronto array/liste dopo le liste)
- regole aggiornate in CLAUDE.md (formato di lezioni.md, passo 13 dell'ingest, controlli del LINT)

## [2026-09-30] ingest | Insertion sort (05-Insertion sort.pdf) | pagine coperte: 1-33
- fonte: [[lezione-05-insertion-sort]]
- entità create (5): insertion-sort, selection-sort, substring-pattern-matching, findmatch, potenza-veloce
- concetti creati (1): logaritmi-nell-analisi
- pagine aggiornate: ordinamento (definizione p. 2, applicazioni p. 3, tabella degli algoritmi), efficienza-degli-algoritmi, invariante-di-ciclo, casi-di-complessita, dominanza-asintotica
- esercizi aggiornati: analisi-del-costo-riga-per-riga (casi 4–5), dimostrazioni-di-correttezza (casi 5–6), stima-dei-tempi-di-esecuzione (caso 5)
- pagina insertion-sort scritta con le sezioni nell'ordine delle slide (pp. 4 → 23), per seguirla durante la lezione
- verifiche eseguibili: ordinamento.py (traccia pp. 5–15 con t_j = 2, 2, 1, 5, 4; Σt_j = n−1 e n(n+1)/2−1; invariante con assert; stabilità; selection sort n(n−1)/2 confronti su ogni input), stringhe_e_logaritmi.py (findmatch: 10 confronti sull'esempio, (n−m+1)m nel caso peggiore; power ≤ 2(⌊lg n⌋+1) moltiplicazioni; H(n) − ln n → 0.577; log_{3/2} 10^6 = 34.07, lg 10^6 = 19.93)
- grafico: grafico-insertion-sort-casi.svg; 14 figure in raw/assets/05-insertion-sort-pN-*.png
- derivazioni espanse: numeri di esecuzioni della tabella di p. 17, caso migliore e peggiore con coefficienti a, b, c espliciti, conservazione dell'invariante, H(n) con integrali, cambio di base del logaritmo, O(lg n) della potenza veloce; risposte 🧩 alle domande senza soluzione (pp. 24, 26, 27, 29, 31)
- refusi/note: codice C++ di p. 23 riceve il vector per valore (ordina una copia); pseudocodice in stile Cormen 2ª ed.; esercizio 2.2.2 = Cormen 2.2-2 (la traccia dice n−1, il codice cicla fino a n); «≈ 35» di p. 33 = ⌈34.07⌉
- revisione di copertura: tutte le 33 pagine citate; ripristinati anche i link alle pagine di titolo/intestazione delle lezioni 01–04 persi con la riorganizzazione di lezioni.md; 0 file orfani, 0 link non risolti, 0 link ripetuti in lezioni.md

## [2026-09-30] query | contraddizione apparente in strutture-contigue-e-collegate (p. 21, punto 2)
- nessuna contraddizione: la slide dice che nelle liste collegate inserimenti e cancellazioni sono più semplici che negli array; la traduzione era ambigua e l'ho riscritta
- aggiunta la sezione «"Più semplice" dipende dall'operazione» con i costi per push front, push_back, insert in posizione i, cancellazione e push/pop, per array (statico/dinamico) e lista (semplice/doppia, con/senza puntatore alla coda)

## [2026-10-01] animazioni | un'animazione per ogni algoritmo
- nuova regola (richiesta dell'utente): ogni algoritmo ha un'animazione che lo mostra in funzione; scritta in CLAUDE.md (struttura, passo 7 dell'ingest, formato entità, sezione «Animazioni degli algoritmi», lint) e in memoria
- generatore output/animazioni/genera_animazioni.py: 13 SVG a fotogrammi (SMIL), ogni fotogramma prodotto eseguendo l'algoritmo, con riga di pseudocodice evidenziata e didascalia per passo
- istanze delle slide: insertion/selection sort su ⟨5, 2, 4, 6, 1, 3⟩, findmatch su abba/aababba, 2^13 con power, somme con n = 4 e n = 3, NearestNeighbor sulla retta, ClosestPair sui 6 punti, EarliestJobFirst/ShortestJobFirst/OptimalScheduling sui 9 film di p. 37 (estremi misurati sui pixel della figura: le scelte coincidono con le slide pp. 39–45 e 48–54); istanze mie dichiarate per OptimalTSP (4 punti) ed ExhaustiveScheduling (4 intervalli)
- animazioni incorporate in cima a «Esempio di esecuzione» delle 13 pagine di algoritmi (creata la sezione in optimal-tsp ed exhaustive-scheduling); verificato che l'SVG si anima in Chromium

## [2026-10-01] query → pagina | correttezza-parziale-e-totale
- nuova pagina concetto [[correttezza-parziale-e-totale]] dalla spiegazione in chat: definizioni (01 p. 9, 03 p. 16), formalizzazione con pre/post-condizione (🧩), tabella «quale strumento dimostra cosa», esempio parzialmente ma non totalmente corretto (🧩), esempi somma_iterativa e somma_ricorsiva
- collegata da lezioni.md (lezione 03, voce 6, e ordine consigliato), index.md, algoritmo-e-problema, invariante-di-ciclo, correttezza-per-induzione

## [2026-10-01] ingest | 06-Merge Sort.pdf (Divide et impera) | pagine coperte: 1-30
- fonte [[lezione-06-merge-sort]]; entità nuove [[torre-di-hanoi]], [[merge]], [[merge-sort]], [[massimo-sottoarray]]; concetti nuovi [[metodo-di-sostituzione]], [[metodo-albero-di-ricorrenza]], [[teorema-dell-esperto]]
- derivazioni espanse: costo di Merge riga per riga, dimensioni ⌈n/2⌉ e ⌊n/2⌋, albero di merge sort con verifica per induzione, sostituzione con c ≥ 2 e casi base T(2), T(3), somma geometrica 16/13, d ≥ 16c/13, esempi dell'esperto con soluzioni esatte, gap 2T(n/2) + n lg n = Θ(n lg² n) (🧩)
- aggiornati [[divide-et-impera]] (ricorrenza generale, tabella esempi), [[equazioni-di-ricorrenza]] (definizione di p. 17, tolto il TODO), [[ordinamento]], [[efficienza-degli-algoritmi]], [[invariante-di-ciclo]], [[correttezza-per-induzione]], [[logaritmi-nell-analisi]], [[insertion-sort]], [[stima-dei-tempi-di-esecuzione]], esercizi [[risoluzione-ricorrenze]] (casi 2–5, 7) e [[dimostrazioni-di-correttezza]] (casi 7–8)
- 16 figure in raw/assets (06-merge-sort-pN-*.png)

## [2026-10-01] ingest | 07-Quicksort.pdf | pagine coperte: 1-25
- fonte [[lezione-07-quicksort]]; entità nuove [[quicksort]], [[partition]], [[quicksort-randomizzato]], [[nuts-and-bolts]]; concetto nuovo [[randomizzazione]]; esercizio nuovo [[progettazione-divide-et-impera]]
- derivazioni espanse: costo e invariante di Partition (conservazione nei due casi), serie aritmetica del caso peggiore, esperto per il caso migliore, albero 9:1 con log_{10/9} n, alternanza buona/cattiva, sostituzione con massimo agli estremi e caso base T(0) (🧩)
- tempo atteso del randomizzato: rimandato al libro come nella slide (📚 Cormen §7.4.2), non ricostruito
- 14 figure in raw/assets (07-quicksort-pN-*.png)
- verifiche numeriche in [[divide_et_impera.py]]; 8 animazioni nuove in output/animazioni (merge, merge-sort, partition, quicksort, quicksort-randomizzato, torre-di-hanoi, nuts-and-bolts, nuts-and-bolts-quadratico), controllate estraendo i fotogrammi
- [[lezioni]]: lezioni 06 e 07 in ordine di slide, «Già lette» in corsivo, ordine consigliato (Merge prima di Merge-Sort, Partition prima di Quicksort); nessun link ripetuto
- controlli: tutte le pagine di 06 e 07 citate, nessun link non risolto, nessun file orfano, ogni algoritmo con animazione

## [2026-10-02] update | findmatch — versione con while
- [[findmatch]]: aggiunta la versione alternativa con `while` e flag `trovato` indicata dal docente a lezione (non nel PDF, codice ricostruito 🧩), con invariante, funzione variante e tabella costo × esecuzioni ($k$ iterazioni, $t_i$ test interni); stessa complessità $O(nm)$
- equivalenza con la versione con `for` verificata su 2005 casi in [[stringhe_e_logaritmi.py]]; nota in [[lezione-05-insertion-sort]]

## [2026-10-10] ingest | 06-Merge Sort (1).pdf (versione aggiornata della lezione 06) | pagine coperte: 1-48
- la nuova versione (48 pagine) sostituisce [[06-Merge Sort.pdf]] (30 pagine): tutti i link del wiki ripuntati alla nuova numerazione (177 link, mappa vecchia → nuova in [[lezione-06-merge-sort]] § Cosa cambia); il vecchio PDF resta in raw/ ed è linkato solo dalla pagina fonte e dall'index
- contenuti nuovi integrati: Hanoi con enunciato e approccio divide et impera (pp. 3–4) in [[torre-di-hanoi]]; primo pseudocodice `MergeSort(A)` con L e R, criticità, versione con indici, memoria ausiliaria in Merge (pp. 9–15) e ricorrenza a domande (p. 23) in [[merge-sort]]; Merge senza sentinelle (p. 15) e «codice completo» (p. 16) in [[merge]]; costruzione dell'albero su pp. 32–35 e S&T «Albero di ricorsione?» (p. 44) in [[metodo-albero-di-ricorrenza]]; pp. 45–48 = slide 30–33 della lezione 05, segnalate nelle pagine relative
- annotazioni a mano del PDF (pp. 4, 7, 9, 11, 15, 22, 23) trascritte accanto alle slide; spiegazioni mie marcate 🧩 (perché non dividere per n, perdita di dati senza copie, assenza di sentinelle a p. 15, caso base di Hanoi)
- figure di 06 rigenerate dalla nuova versione (22 in raw/assets, nomi con la nuova pagina; le 16 vecchie rimosse, restano nella storia git); didascalie delle animazioni e commenti di [[divide_et_impera.py]] aggiornati, animazioni rigenerate
- [[lezioni]]: lezione 06 riscritta sulla nuova numerazione, con ordine consigliato; nessun link ripetuto
- controlli: tutte le 48 pagine citate, nessun link non risolto, nessun file orfano

## [2026-10-14] ingest | 07-Quicksort 1.pdf (versione aggiornata della lezione 07) | pagine coperte: 1-25
- la nuova versione sostituisce [[07-Quicksort.pdf]]: stesse 25 pagine nello stesso ordine (confronto testo e pixel), unica differenza le annotazioni a mano di p. 4; 174 link ripuntati, numeri di pagina invariati; il vecchio PDF resta in raw/ ed è linkato dalla pagina fonte e dall'index
- annotazioni di p. 4 trascritte in [[quicksort]] § Pseudocodice; «pivot piccolo: troppi swap / pivot grande: sposto solo una barriera» segnalata come ⚠️ contraddizione con la regola di Partition (p. 6), verificata con il codice (pivot massimo: 7 scambi; pivot minimo: 0 scambi)
- [[quicksort]] § Complessità riorganizzata per metodo: ricorrenza $T(q) + T(n-q-1) + \Theta(n)$ ricavata dallo pseudocodice, tabella caso → $q$ → ricorrenza → metodo → risultato, e per ogni caso «come funziona il metodo» + applicazione passo per passo (srotolamento, teorema dell'esperto, albero di ricorrenza, sostituzione); tolte le digressioni
- nuova figura raw/assets/07-quicksort-p4-pseudocodice-quicksort.png; [[lezioni]], [[index]], [[lezione-07-quicksort]] aggiornati

## [2026-10-28] ingest | 08-Grafi e alberi.pdf | pagine coperte: 1-44
- fonte [[lezione-08-grafi-e-alberi]]; concetti nuovi [[grafo]], [[tipi-di-grafo]], [[albero]]; strutture dati nuove [[matrice-di-adiacenza]], [[liste-di-adiacenza]]
- derivazioni espanse: somma dei gradi $= 2m$, massimo di archi $n(n-1)/2$, costi della tabella matrice/liste riga per riga, $n - 1$ archi di un albero per induzione, altezza dell'albero $k$-ario perfetto $h = \log_k(n(k-1)+1) - 1$ (🧩)
- appunti a mano trascritti (pp. 3, 8, 12, 27, 29, 39); ⚠️ «più nodi che archi → non connesso» non vale in generale
- animazione nuova: costruzione delle liste di adiacenza con `insert_edge`; verifiche in [[grafi_e_alberi.py]]; 22 figure in raw/assets

## [2026-10-28] ingest | 09-Alberi binari ricerca.pdf | pagine coperte: 1-21
- fonte [[lezione-09-alberi-binari-di-ricerca]]; strutture dati nuove [[coda-di-priorita]], [[albero-binario-di-ricerca]]; algoritmi nuovi [[inorder-tree-walk]], [[tree-search]], [[tree-minimum-maximum]], [[tree-successor]], [[tree-insert]], [[tree-delete]], ognuno con animazione
- derivazioni espanse: visita in ordine $\Theta(n)$ con il metodo di sostituzione (il parametro $k$ si elimina), ricerca $O(h)$ per srotolamento sull'altezza, $O(h)$ di minimo, successore, inserimento, eliminazione; correttezze per induzione e invarianti (🧩)
- ⚠️ l'albero di p. 18 non è il risultato dell'inserimento di 19 di p. 17; verifiche sugli alberi delle slide in [[grafi_e_alberi.py]]; 18 figure in raw/assets
- esercizi: [[risoluzione-ricorrenze]] casi 8–9, [[dimostrazioni-di-correttezza]] caso 11

## [2026-10-28] riorganizzazione | lezioni come libro
- [[lezioni]] ridotto a indice: per ogni lezione solo i link alle pagine, una volta sola, nell'ordine di lettura (apertura = pagina fonte, poi l'ordine delle slide; materiale di supporto a1 dopo la lezione 00)
- descrizioni, intervalli di slide, «già lette» e ordine consigliato spostati nella sezione «Percorso della lezione» delle pagine fonte
- barra «← precedente · Indice · successiva →» in fondo a tutte le 88 pagine, generata da [[libro.py]] (marcatori `nav:inizio`/`nav:fine`); regole aggiornate in CLAUDE.md e nella memoria

## [2026-11-26] ingest | Lezioni 10–15 (Heap e Heapsort, Alberi rosso-neri, Alberi auto-aggiustanti, Algoritmi di visita di un grafo, Backpropagation, Backtracking) | pagine coperte: 1–50, 1–48, 1–16, 1–53, 1–30, 1–24
- nuove pagine entità, concetti, esercizi e fonti per le lezioni 10–15; 19 nuove animazioni SVG; codice di verifica in `output/codice/` (heap, alberi_rosso_neri, splay_tree, visite_di_grafi, backpropagation, backtracking)
- PDF 03, 05 e 06 (1) aggiornati dal docente (pagine inserite e appunti a mano): riferimenti di pagina rimappati; le annotazioni a mano sulle slide già ingestite non sono ancora integrate nelle pagine

## [2026-11-26] riorganizzazione | allineamento al template wiki-template e sito di studio
- CLAUDE.md riscritto secondo il template; aggiunti `corso.toml`, `README.md`, `requirements.txt`, `modelli/`, `.github/workflows/sito.yml`, `output/crea_sito.py` (esteso: `concetti` può nominare pagine entità), `crea_pdf.py`, `controlla_corso.py`, `config_corso.py`
- [[corso-completo]]: testo di studio delle lezioni 0–15 (le lezioni 1–9 assemblate dalle pagine esistenti)
- riferimenti ai PDF spostati nei titoli di sezione in tutte le pagine

## [2026-12-03] ingest | Lezioni 16–17 (Algoritmi paralleli, Analisi ammortizzata) | pagine coperte: 1–39, 1–55
- nuove pagine: 16 (fonte, 3 concetti, 6 entità) e 17 (fonte, 5 concetti, 2 entità); sezioni per concetto in [[corso-completo]] con più spiegazioni delle lezioni precedenti
- notazione: per il costo di una *sequenza* di operazioni si usa $S(n)$ (non $T(n)$ delle slide), $\hat c$ costo ammortizzato, $K$ costante (⚠️ in [[analisi-ammortizzata]])
- 9 nuove animazioni SVG in [[genera_animazioni.py]]; codice di verifica [[algoritmi_paralleli.py]] e [[analisi_ammortizzata.py]]
- refusi/note: righe di FIB scombinate (p. 10), apice mancante in Merge-Sort′ (p. 29), $\Omega(\lg^2 n)$ di P-Merge solo asserito (❓), slide p. 39 fuori contesto; DELETE di splay (L17) diverso da quello della L12

## [2026-12-09] ingest | Implementazione dei dizionari (18 - Dizionari.pdf) | pagine coperte: 1–15
- fonte [[lezione-18-dizionari]], confronto delle implementazioni, indirizzamento diretto e animazione delle tre operazioni
- figure delle pp. 4, 5, 10 e testo delle slide 6–9, incluse le ipotesi delle tabelle di costo
- ⚠️ corretti i casi limite di predecessore e successore invertiti nella slide 7
