"""Algoritmi paralleli (lezione 16): lavoro, durata e parallelismo di P-FIB, Merge-Sort', P-Merge e P-Merge-Sort.

Serve solo a VERIFICARE i numeri citati nelle pagine del wiki. Gli indici dello pseudocodice partono da 1 (le slide):
nel codice gli array sono liste Python con indici da 0, e ogni funzione traduce esplicitamente gli indici.
Il parallelismo non e' eseguito davvero: ogni algoritmo viene eseguito in modo SERIALE e, in parallelo,
si calcolano il lavoro T1 (somma dei costi) e la durata Tinf (lunghezza del cammino critico) con le regole
    serie:      lavoro = somma,  durata = somma
    parallelo:  lavoro = somma,  durata = massimo        (spawn ... sync)
"""
import math
import random


# ------------------------------------------------------------------ Fibonacci
def fib_chiamate(n):
    """Numero di chiamate di FIB(n) (slide 10-13): C(n) = C(n-1) + C(n-2) + 1, C(0) = C(1) = 1."""
    return 1 if n <= 1 else fib_chiamate(n - 1) + fib_chiamate(n - 2) + 1


def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# ------------------------------------------------------------------ DAG di calcolo di P-FIB (slide 14-18)
def dag_pfib(n):
    """DAG a livello di strand. Ogni chiamata con n >= 2 ha tre strand:
         nero  = righe 1-3 (test, spawn di P-FIB(n-1)),
         grigio = righe 4-5 (chiamata P-FIB(n-2) e sync),
         bianco = riga 6 (return x+y).
       Una chiamata di base (n <= 1) e' un solo strand (riga 2).
       Ritorna (archi, nodi, primo, ultimo): primo/ultimo = primo e ultimo strand della chiamata."""
    archi, nodi = [], []

    def nuovo(nome):
        nodi.append(nome)
        return len(nodi) - 1

    def chiamata(k, tag):
        if k <= 1:
            v = nuovo(f"{tag}:base({k})")
            return v, v
        nero, grigio, bianco = nuovo(f"{tag}:nero"), nuovo(f"{tag}:grigio"), nuovo(f"{tag}:bianco")
        p1, u1 = chiamata(k - 1, tag + "s")      # figlio generato (spawn)
        p2, u2 = chiamata(k - 2, tag + "c")      # figlio chiamato
        archi.extend([(nero, grigio), (nero, p1), (grigio, p2), (u1, bianco), (u2, bianco)])
        return nero, bianco

    p, u = chiamata(n, "r")
    return archi, nodi, p, u


def lavoro_durata(archi, nodi):
    """Lavoro = numero di strand; durata = numero di strand del cammino piu' lungo (ogni strand costa 1)."""
    succ = {i: [] for i in range(len(nodi))}
    for a, b in archi:
        succ[a].append(b)
    memo = {}

    def lungo(v):
        if v not in memo:
            memo[v] = 1 + max((lungo(w) for w in succ[v]), default=0)
        return memo[v]

    return len(nodi), max(lungo(v) for v in range(len(nodi)))


def schedulazione_greedy(archi, nodi, P):
    """Scheduler goloso: a ogni istante esegue fino a P strand pronti. Ritorna il tempo T_P."""
    n = len(nodi)
    pred = {i: 0 for i in range(n)}
    succ = {i: [] for i in range(n)}
    for a, b in archi:
        succ[a].append(b)
        pred[b] += 1
    pronti = [i for i in range(n) if pred[i] == 0]
    fatti, tempo = 0, 0
    while fatti < n:
        eseguiti, pronti = pronti[:P], pronti[P:]
        for v in eseguiti:
            for w in succ[v]:
                pred[w] -= 1
                if pred[w] == 0:
                    pronti.append(w)
        fatti += len(eseguiti)
        tempo += 1
    return tempo


# ------------------------------------------------------------------ Ricerca binaria (slide 33)
def binary_search(x, T, p, r):
    """Binary-Search(x,T,p,r) con indici da 1: T e' una lista 0-based ma T[i-1] e' l'i-esimo elemento."""
    low = p
    high = max(p, r + 1)
    passi = 0
    while low < high:
        mid = (low + high) // 2
        passi += 1
        if x <= T[mid - 1]:
            high = mid
        else:
            low = mid + 1
    return high, passi


# ------------------------------------------------------------------ P-Merge (slide 31-36)
def p_merge(T, p1, r1, p2, r2, A, p3):
    """Fonde T[p1..r1] e T[p2..r2] (indici da 1, T e A liste 0-based) in A[p3..]. Ritorna (lavoro, durata)."""
    n1, n2 = r1 - p1 + 1, r2 - p2 + 1
    if n1 < n2:                                  # si assume n1 >= n2: scambio i ruoli
        p1, p2, r1, r2, n1, n2 = p2, p1, r2, r1, n2, n1
    if n1 == 0:
        return 0, 0                              # caso base: entrambi vuoti
    q1 = (p1 + r1) // 2
    x = T[q1 - 1]
    q2, passi = binary_search(x, T, p2, r2)
    q3 = p3 + (q1 - p1) + (q2 - p2)
    A[q3 - 1] = x
    w1, d1 = p_merge(T, p1, q1 - 1, p2, q2 - 1, A, p3)          # spawn
    w2, d2 = p_merge(T, q1 + 1, r1, q2, r2, A, q3 + 1)          # chiamata
    return passi + 1 + w1 + w2, passi + 1 + max(d1, d2)         # costo di ricerca+scrittura, poi il piu' lungo


def p_merge_sort(A, p, r, B, s):
    """P-Merge-Sort(A,p,r,B,s): ordina A[p..r] in B[s..s+n-1]. Ritorna (lavoro, durata)."""
    n = r - p + 1
    if n == 1:
        B[s - 1] = A[p - 1]
        return 1, 1
    T = [0] * n
    q = (p + r) // 2
    qq = q - p + 1
    w1, d1 = p_merge_sort(A, p, q, T, 1)
    w2, d2 = p_merge_sort(A, q + 1, r, T, qq + 1)
    w3, d3 = p_merge(T, 1, qq, qq + 1, n, B, s)
    return w1 + w2 + w3, max(d1, d2) + d3


def merge_sort_primo(A, p, r):
    """Merge-Sort'(A,p,r): spawn sulla prima ricorsione, Merge seriale (costo n). Ritorna (lavoro, durata)."""
    if p >= r:
        return 1, 1
    q = (p + r) // 2
    w1, d1 = merge_sort_primo(A, p, q)
    w2, d2 = merge_sort_primo(A, q + 1, r)
    n = r - p + 1
    return w1 + w2 + n, max(d1, d2) + n


if __name__ == "__main__":
    print("== Fibonacci seriale: chiamate di FIB(n) = 2*F(n+1) - 1 e rapporto con phi^n")
    phi = (1 + 5 ** 0.5) / 2
    for n in (1, 2, 3, 4, 5, 10, 20, 30):
        c = fib_chiamate(n)
        assert c == 2 * fibonacci(n + 1) - 1
        print(f"  n={n:2d}  chiamate={c:8d}  F(n)={fibonacci(n):7d}  chiamate/phi^n={c / phi ** n:.3f}")

    print("== P-FIB(4): lavoro e durata (slide 18)")
    archi, nodi, _, _ = dag_pfib(4)
    T1, Tinf = lavoro_durata(archi, nodi)
    print(f"  T1={T1}, Tinf={Tinf}, parallelismo={T1 / Tinf:.3f}")
    assert (T1, Tinf) == (17, 8)

    print("== P-FIB(n): lavoro 3*(chiamate interne)+(chiamate base) = 2*chiamate(n)... e durata lineare")
    for n in range(2, 11):
        a, v, _, _ = dag_pfib(n)
        w, d = lavoro_durata(a, v)
        print(f"  n={n:2d}  T1={w:5d}  Tinf={d:3d}  parallelismo={w / d:8.2f}")
    print("== Legge della durata e del lavoro: T_P >= max(T_inf, T1/P) su P-FIB(4)")
    for P in (1, 2, 3, 4, 8):
        tp = schedulazione_greedy(archi, nodi, P)
        print(f"  P={P}: T_P={tp}  limite={max(Tinf, math.ceil(T1 / P))}  speedup={T1 / tp:.2f}")
        assert tp >= max(Tinf, math.ceil(T1 / P)) and tp <= T1 / P + Tinf

    print("== Ricerca binaria (slide 33)")
    T = [3, 5, 5, 8, 13, 21]
    for x in (1, 5, 6, 21, 40):
        print(f"  x={x:2d} -> q={binary_search(x, T, 1, len(T))[0]}")
    assert binary_search(7, T, 1, 0)[0] == 1            # sottoarray vuoto: restituisce p

    print("== P-Merge e P-Merge-Sort: correttezza e crescita")
    random.seed(1)
    for n in (8, 16, 64, 256, 1024, 4096):
        a = sorted(random.sample(range(10 * n), n // 2))
        b = sorted(random.sample(range(10 * n), n // 2))
        TT = a + b
        A = [None] * n
        w, d = p_merge(TT, 1, n // 2, n // 2 + 1, n, A, 1)
        assert A == sorted(TT)
        v = random.sample(range(10 * n), n)
        B = [None] * n
        wm, dm = p_merge_sort(v, 1, n, B, 1)
        assert B == sorted(v)
        w1, d1 = merge_sort_primo(v, 1, n)
        lg = math.log2(n)
        print(f"  n={n:5d} | P-Merge: lavoro={w:5d} (/n={w / n:.2f}) durata={d:3d} (/lg^2n={d / lg ** 2:.2f})"
              f" | P-MS: lavoro={wm:7d} (/nlgn={wm / (n * lg):.2f}) durata={dm:4d} (/lg^3n={dm / lg ** 3:.2f})"
              f" par={wm / dm:7.1f} | MS': lavoro={w1:6d} durata={d1:5d} par={w1 / d1:.2f}")
    print("tutto verificato")
