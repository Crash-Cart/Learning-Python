from decimal import Decimal, getcontext

precision = 50
getcontext().prec = precision

C = 426880 * Decimal(10005).sqrt()

k = 0
M = 1
L = 13591409
X = 1
K = 6
S = L

pi_digits = "3."

try:
    while True:
        if k > 0:
            M = (K**3 - 16*K) * M // (k**3)
            L += 545140134
            X *= -262537412640768000
            S += Decimal(M * L) / X
            K += 12

        # increase precision
        precision += 10
        getcontext().prec = precision

        pi = C / S
        pi_str = str(pi)

        # remove "3."
        new_digits = pi_str[2:]

        # append only unseen digits
        if len(new_digits) > len(pi_digits) - 2:
            pi_digits = "3." + new_digits

        print("\rπ = " + pi_digits, end="", flush=True)

        k += 1

except KeyboardInterrupt:
    print("\nStopped.")
