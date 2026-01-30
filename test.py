import threading

sem = threading.Semaphore(5)
sem.acquire()
sem.acquire()
sem.acquire()
sem.release()

# Pour connaître la valeur actuelle :
valeur = sem._value
print(f"Valeur actuelle du sémaphore : {valeur}")