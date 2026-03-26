import time
import winsound

cont = 10

while cont > 0:
    print(cont)
    time.sleep(1)
    cont -= 1

print("FIM!")

winsound.Beep(1000, 1000)  # frequência, duração (ms)