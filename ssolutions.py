from decimal import Decimal, getcontext
import time

# start precision (will grow)
precision = 50
getcontext().prec = precision

C = 426880 * Decimal(10005).sqrt()

k = 0
M = 1
L = 13591409
X = 1
K = 6
S = L

try:
    while True:
        if k > 0:
            M = (K**3 - 16*K) * M // (k**3)
            L += 545140134
            X *= -262537412640768000
            S += Decimal(M * L) / X
            K += 12

        # increase precision as we go
        precision += 2
        getcontext().prec = precision

        pi = C / S

        print(f"\rπ ≈ {pi} | terms={k} | prec={precision}", end="", flush=True)

        k += 1

except KeyboardInterrupt:
    print("\nStopped.")
