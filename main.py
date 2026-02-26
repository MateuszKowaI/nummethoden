import numpy as np

def zad1():
    a_float, b_float, c_float = np.float32(0.1), np.float32(0.2), np.float32(0.3)
    print(a_float + b_float == c_float)
    a, b, c = 0.1, 0.2, 0.3
    print(a + b == c)
    #double64 jest długi i występuje niedokładność w zapisie ułamka. float32 jest krótszy i obcina ułamek, w tym zaistniałą niedokładność

def zad2():
    duze = 1e16 #10^16
    male = 1.2345
    print(duze + male - duze)

def zad3():
    float = np.float32(0.1)
    double = np.float64(0.1)
    print(f"{float:.20f}")
    print(f"{double:.20f}")

def zad4():
    print(0.3 * 3 + 0.1)
    print(np.ceil(0.3 * 3 + 0.1))
    print(np.floor(0.3 * 3 + 0.1))

def zad5():
    print(1.0000001 -  1.0000000)
    print(1.0000002 - 1.0000001)
    #różnica w zapisie floatów, np. 1.0000001$1.0000001 to w rzeczywistości 1.0000001000000000583867176737112458795309066772460937500

def zad6():
    print(1.0 / 0.0)
    print(0.0 / 0.0)
    #ZeroDivisionError

def zad7():
    float32 = np.float32(1.0)
    epsilon32 = np.float32(1.0)

    while np.float32(float32 + (epsilon32 / np.float32(2.0))) > float32:
        epsilon32 /= np.float32(2.0)
    print(epsilon32)

    double64 = np.float64(1.0)
    epsilon64 = np.float64(1.0)

    while np.float64(double64 + (epsilon64 / np.float64(2.0))) > double64:
        epsilon64 /= np.float64(2.0)
    print(epsilon64)

def zad8():
    petelka = 0
    for _ in range(1000000):
        petelka += 0.0001
    print(petelka)
    print(0.0001 * 1000000)
    #ułamek 0.0001 zamieniony na binarkę ma nieskończone rozwinięcie i musi być gdzieś ucięty, co generuje błąd. przy mnożeniu błąd tylko raz, przy pętli błąd milion razy

def zad9():
    suma1 = 0
    suma2 = 0
    for i in range(1, 1000001):
        suma1 += 1.0 / i
    for i in range(1000000, 0, -1):
        suma2 += 1.0 / i
    print(suma1)
    print(suma2)
    #zaczynając sumowanie od dużych wartości do mniejszych dostajemy większy błąd

def f(x):
    return np.sqrt(x**2 + 1) - 1

def g(x):
    return (x**2) / (np.sqrt(x**2 + 1) + 1)

def zad10():
    print(g(8 ** (-1)), " ", f(8 ** (-1)))
    print(g(8 ** (-2)), " ", f(8 ** (-2)))
    print(g(8 ** (-3)), " ", f(8 ** (-3)))
    print(g(8 ** (-4)), " ", f(8 ** (-4)))

if __name__ == '__main__':
    zad10()