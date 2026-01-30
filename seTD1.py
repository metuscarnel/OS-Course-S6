from interrupts import *
import threading

def handleWriteFinished():
    print("Fini d'écrire !")  

registerInterruptHandler(DISK_WRITE_FINISHED, handleWriteFinished)  

def handleReadFinished(cell):
    print("Lu donnée %s !" % cell)
registerInterruptHandler(DISK_READ_FINISHED, handleReadFinished)
def is_semaphore_available(sem):
    if sem.acquire(blocking=False):  # essaie d'acquérir
        sem.release()                # remet immédiatement
        return True
    return False
taille = 10
tampon = [0] * taille
head_write = 0
head_read = 0

sem_tampon = threading.Semaphore(1) 
#mutex pour protéger l'accès au tampon
def readBuffer(position:int):
    if sem_tampon._value == 0:
        print("Pointeur en cours d'utilisation, patientez...")
    else:
        sem_tampon.acquire()
        data = tampon[position]
        global head_read
        head_read = (head_read +1) % taille
        sem_tampon.release()
        print(f"Donnée lue : {data}")
        return data


def writeBuffer(position:int , new_value:int):
    if sem_tampon._value == 0:
        print("Pointeur en cours d'utilisation, patientez...")
    else:
        sem_tampon.acquire()
        tampon[position] = new_value
        global head_write
        head_write = (head_write +1) % taille
        sem_tampon.release()
        print(f"Donnée écrite : {new_value}")


def producer():
    print("Démarrage d'un producteur...")
    writeBuffer(head_write, 30)
    sleep(1)
    print("Valeur de la tête d'écriture : ", head_write)

    
def consumer():
    print("Démarrage d'un consommateur...")
    sleep(1)
    readBuffer(head_read)
    print("Valeur de la tête de lecture : ", head_read - 1)




threading.Thread(target = producer).start()
threading.Thread(target = consumer).start()
print(tampon[0:10])



   


    
    

