import time
import sys

for i in range(21):
    bar = "#" * i + "-" * (20 - i)
    print(f"\r[{bar}] {i*5}%", end="")
    time.sleep(0.1)

print()

spinner = "|/-\\"

for i in range(20):
    print(spinner[i % 4], end="\b", flush=True)
    time.sleep(0.1)

print("Done")

length = 20

YELLOW = "\033[33m"
WHITE = "\033[37m"
RESET = "\033[0m"

for i in range(length + 1):
    eaten = "c" * i

    # chomping mouth
    if i < length:
        mouth = "C" if i % 2 == 0 else "c"
    else:
        mouth = ""

    remaining = "-" * (length - i)

    pacman = f"{YELLOW}{eaten}{mouth}{RESET}"
    bar = f"{WHITE}{remaining}{RESET}"

    # 🔥 KEY PART
    sys.stdout.write("\r\033[K")  # carriage return + clear line
    sys.stdout.write(pacman + bar)
    sys.stdout.flush()

    time.sleep(0.12)

print("\nDone!")


for i in range(101):
    print(f"\r{i}%", end="", flush=True)
    time.sleep(0.05)
