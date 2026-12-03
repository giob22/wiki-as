"""Analisi ammortizzata (lezione 17): pila con MULTIPOP, contatore binario e potenziale degli splay tree.

Serve a VERIFICARE i numeri delle pagine del wiki. Notazione del wiki (non quella delle slide):
    S(n)   = costo totale REALE di una sequenza di n operazioni   (le slide lo chiamano T(n))
    c_i    = costo reale della i-esima operazione
    ch_i   = costo ammortizzato della i-esima operazione           (c-cappello)
    Phi    = funzione potenziale
Gli indici del contatore partono da 0 (A[0] = bit meno significativo), come nelle slide di questa lezione.
"""
import math
import sys
import random

from splay_tree import Nodo, Splay

sys.setrecursionlimit(20000)


# ------------------------------------------------------------------ pila con MULTIPOP (slide 7-10, 18-20, 26)
class Pila:
    def __init__(self):
        self.v = []

    def push(self, x):
        self.v.append(x)
        return 1

    def pop(self):
        if self.v:
            self.v.pop()
            return 1
        return 0                                     # POP su pila vuota: nessun evento elementare

    def multipop(self, k):
        m = min(k, len(self.v))
        del self.v[len(self.v) - m:]
        return m


def sequenza_pila(ops):
    """Esegue le operazioni ('push',), ('pop',), ('multipop',k) e ritorna (costi reali, lunghezze della pila dopo ogni op)."""
    P, costi, dim = Pila(), [], []
    for op in ops:
        if op[0] == "push":
            costi.append(P.push(0))
        elif op[0] == "pop":
            costi.append(P.pop())
        else:
            costi.append(P.multipop(op[1]))
        dim.append(len(P.v))
    return costi, dim


# ------------------------------------------------------------------ contatore binario (slide 11-16, 21, 27)
def increment(A):
    """INCREMENT(A) delle slide, A lista di k bit (A[0] = bit meno significativo). Ritorna (reset t, set s)."""
    k = len(A)
    i = 0
    t = 0
    while i < k and A[i] == 1:
        A[i] = 0
        t += 1
        i += 1
    s = 0
    if i < k:
        A[i] = 1
        s = 1
    return t, s


def flip_totali(k, n, iniziale=None):
    A = list(iniziale) if iniziale else [0] * k
    tot, per_bit = 0, [0] * k
    for _ in range(n):
        prima = A[:]
        t, s = increment(A)
        tot += t + s
        for j in range(k):
            per_bit[j] += prima[j] != A[j]
    return tot, per_bit


# ------------------------------------------------------------------ splay tree: potenziale (slide 38-42)
def dimensione(x):
    return 0 if x is None else 1 + dimensione(x.left) + dimensione(x.right)


def rango(x):
    return math.log2(dimensione(x))


def nodi(x):
    if x is None:
        return []
    return nodi(x.left) + [x] + nodi(x.right)


def potenziale(T):
    return sum(rango(x) for x in nodi(T.root))


def catena(n):
    """BST di chiavi 1..n con ogni nodo figlio destro del precedente (slide 40: 'Prima: catena')."""
    T = Splay()
    prec = None
    for k in range(1, n + 1):
        x = Nodo(k)
        if prec is None:
            T.root = x
        else:
            prec.right, x.p = x, prec
        prec = x
    return T


def trova(T, k):
    x = T.root
    while x.key != k:
        x = x.left if k < x.key else x.right
    return x


def costruisci(chiavi):
    T = Splay()
    for k in chiavi:
        z = Nodo(k)
        y, x = None, T.root
        while x is not None:
            y = x
            x = x.left if k < x.key else x.right
        z.p = y
        if y is None:
            T.root = z
        elif k < y.key:
            y.left = z
        else:
            y.right = z
    return T


if __name__ == "__main__":
    print("== Multipop: 4 PUSH, due MULTIPOP(3) -> 6 operazioni, 8 eventi (slide 8)")
    costi, dim = sequenza_pila([("push",)] * 4 + [("multipop", 3), ("multipop", 3)])
    print("  costi", costi, "somma", sum(costi), " dimensioni", dim)
    assert sum(costi) == 8

    print("== Multipop: S(n) <= 2n su sequenze casuali (aggregazione: p + r <= 2p <= 2n)")
    random.seed(7)
    for n in (10, 100, 1000, 10000):
        ops = [random.choice([("push",), ("pop",), ("multipop", random.randint(1, 50))]) for _ in range(n)]
        costi, dim = sequenza_pila(ops)
        p = sum(1 for o in ops if o[0] == "push")
        assert sum(costi) <= 2 * p <= 2 * n
        print(f"  n={n:5d}  S(n)={sum(costi):6d}  2p={2 * p:6d}  2n={2 * n:6d}  costo massimo singolo={max(costi)}")

    print("== Multipop: credito dell'accantonamento (PUSH paga 2, il resto 0) mai negativo, = elementi in pila")
    ops = [random.choice([("push",), ("push",), ("pop",), ("multipop", random.randint(1, 8))]) for _ in range(5000)]
    credito = 0
    P = Pila()
    for op in ops:
        if op[0] == "push":
            c = P.push(0)
            tariffa = 2
        elif op[0] == "pop":
            c = P.pop()
            tariffa = 0
        else:
            c = P.multipop(op[1])
            tariffa = 0
        credito += tariffa - c
        assert credito == len(P.v) >= 0
    print("  credito = numero di elementi della pila, sempre >= 0 (verificato su 5000 operazioni)")

    print("== Contatore: 8 incrementi su 4 bit -> 15 flip, non 8*4 = 32 (slide 14-15)")
    tot, per_bit = flip_totali(4, 8)
    print("  totale", tot, " flip per bit A[0..3]:", per_bit)
    assert tot == 15 and per_bit == [8, 4, 2, 1]
    A = [1, 1, 1, 0]
    t, s = increment(A)
    print("  0111 -> 1000:", t, "reset e", s, "set, costo", t + s)
    A = [1, 1, 1, 1]
    t, s = increment(A)
    print("  1111 -> 0000:", t, "reset e", s, "set, costo", t + s)

    print("== Contatore: S(n) < 2n e flip del bit j = floor(n/2^j)")
    for n in (1, 5, 8, 100, 1000, 12345):
        tot, per_bit = flip_totali(20, n)
        assert tot < 2 * n and all(per_bit[j] == n // 2 ** j for j in range(20))
        print(f"  n={n:6d}  S(n)={tot:6d}  2n={2 * n:6d}")
    print("== Contatore da stato iniziale arbitrario: S(n) <= 2n + b0 (appendice)")
    for _ in range(5):
        k = 8
        ini = [random.randint(0, 1) for _ in range(k)]
        b0 = sum(ini)
        for n in (3, 50):
            tot, _ = flip_totali(k, n, ini)
            assert tot <= 2 * n + b0
            print(f"  A0={ini} b0={b0} n={n:3d} S(n)={tot:4d} <= 2n+b0={2 * n + b0}")

    print("== Potenziale dell'albero (slide 38-40)")
    T = catena(5)
    print("  catena di 5 nodi: Phi =", round(potenziale(T), 3), "(slide 6,907)")
    assert abs(potenziale(T) - 6.907) < 5e-4
    rot_prima = T.rotazioni
    x = trova(T, 5)
    T.splay(x)
    rot = T.rotazioni - rot_prima
    phi1 = potenziale(T)
    print("  dopo Splay(5): rotazioni", rot, " Phi =", round(phi1, 3), " Delta =", round(phi1 - math.log2(120), 3),
          " ch =", round(rot + phi1 - math.log2(120), 3))
    assert rot == 4 and abs(phi1 - 5.322) < 5e-4
    print("  struttura dopo lo splay:", "radice", T.root.key, "figli", T.root.left.key if T.root.left else None,
          T.root.right.key if T.root.right else None)
    print("  catena di 4 nodi: Phi = log2(24) =", round(math.log2(24), 3), "; albero di 4 nodi bilanciato: log2(8) = 3")

    print("== Lemma di accesso: costo ammortizzato di uno splay <= 1 + 3(r'(x) - r(x)) su alberi casuali")
    random.seed(3)
    peggior = 0.0
    for prova in range(2000):
        n = random.randint(2, 40)
        chiavi = random.sample(range(1, 200), n)
        T = costruisci(chiavi)
        # qualche accesso preliminare per ottenere forme varie
        for _ in range(random.randint(0, 5)):
            T.splay(trova(T, random.choice(chiavi)))
        k = random.choice(chiavi)
        x = trova(T, k)
        r0, f0, rot0 = rango(x), potenziale(T), T.rotazioni
        T.splay(x)
        rot = T.rotazioni - rot0
        ch = rot + potenziale(T) - f0
        limite = 1 + 3 * (rango(T.root) - r0)
        assert ch <= limite + 1e-9, (chiavi, k, ch, limite)
        peggior = max(peggior, ch - limite)
    print("  2000 splay verificati; scarto massimo (ch - limite) =", round(peggior, 4), "(deve essere <= 0)")

    print("== Splay tree: m operazioni, n nodi: costo totale <= 3m log2(n)+... (esperimento)")
    for n in (100, 1000):
        T = costruisci(range(1, n + 1))                  # catena di n nodi: forma peggiore
        phi0 = potenziale(T)
        T.rotazioni = 0
        m = 3 * n
        for _ in range(m):
            T.splay(trova(T, random.randint(1, n)))
        limite = m * (1 + 3 * math.log2(n)) + phi0
        print(f"  n={n:5d} m={m:5d} rotazioni={T.rotazioni:7d}  limite m(1+3 log2 n)+Phi0={limite:9.0f}")
        assert T.rotazioni <= limite
    print("tutto verificato")
