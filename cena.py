print("Ciao! Stasera ti aiuto io a scegliere la cena.")

import random

""" # 1. Creiamo la lista dei piatti (si usano le parentesi quadre)
piatti = ["pizza", "sushi", "pasta", "hamburger", "patate fritte"]

print("--- GENERATORE DI CENA AUTOMATICO ---")

# 2. Chiediamo all'utente di premere Invio
input("Premi INVIO per scoprire cosa mangerai stasera...")

# 3. Il computer sceglie un elemento a caso dalla lista
scelta = random.choice(piatti)

# 4. Comunichiamo il risultato
print("La mia decisione è definitiva: stasera si mangia " + scelta + "!") """

# La tua lista aggiornata
# piatti = ["pizza", "sushi", "pasta", "hamburger", "patate fritte", "insalata","bistecca"]

# print("--- IL TUO ASSISTENTE PER LA CENA ---")

# # Creiamo una variabile per capire se l'utente è contento
# soddisfatto = False

# # Finché l'utente NON è soddisfatto, il ciclo continua
# while soddisfatto == False:
#     scelta = random.choice(piatti)
#     print("\nChe ne dici di: " + scelta.upper() + "?")
    
#     risposta = input("Ti va bene? (scrivi 'si' per accettare, 'no' per cambiare): ")

#     if risposta.lower() == "si":
#         print("Ottimo! Buon appetito!")
#         soddisfatto = True  # Questo interrompe il ciclo
#     else:
#         print("Uhm, ok... cerco qualcos'altro...")

# print("\nProgramma terminato. A tavola!")

# piatti = ["pizza", "sushi", "pasta", "hamburger", "patate fritte", "insalata","bistecca"]

# print("--- ASSISTENTE CENA INTELLIGENTE ---")

# soddisfatto = False

# while soddisfatto == False:
#     # Controlliamo prima se ci sono ancora piatti nella lista
#     if len(piatti) == 0:
#         print("Hai scartato tutto! Non so più cosa proporti... digiuno?")
#         break # Il comando 'break' rompe il ciclo forzatamente

#     scelta = random.choice(piatti)
#     print("\nChe ne dici di: " + scelta.upper() + "?")
    
#     risposta = input("Ti va bene? (si/no): ")

#     if risposta.lower() == "si":
#         print("Evviva! Sapevo che avremmo trovato un accordo.")
#         soddisfatto = True
#     else:
#         # La magia è qui: rimuoviamo il piatto scartato dalla lista
#         piatti.remove(scelta)
#         print("Ok, tolgo " + scelta + " dalla lista dei candidati...")

# La nostra lista di partenza
piatti = ["pizza", "sushi", "pasta", "hamburger", "patate fritte"]

print("--- ASSISTENTE CENA SUPER INTELLIGENTE ---")

# 1. Fase di personalizzazione della lista
risposta_aggiunta = input("Vuoi aggiungere un piatto alla lista prima di scegliere? (si/no): ")

if risposta_aggiunta.lower() == "si":
    nuovo_piatto = input("Cosa vorresti mangiare che non è in lista? ")
    
    # Aggiungiamo il nuovo piatto alla lista esistente
    piatti.append(nuovo_piatto.lower())
    print("Perfetto! Ho aggiunto '" + nuovo_piatto + "' alla lista.")
    print("I piatti disponibili ora sono:", piatti)

print("\nBene, iniziamo la selezione...")

# 2. Il ciclo di scelta (quello che abbiamo scritto prima)
soddisfatto = False

while soddisfatto == False: # Nota: usiamo la logica di prima
    if len(piatti) == 0:
        print("\nHai scartato tutto! Non so più cosa proporti... digiuno?")
        break

    scelta = random.choice(piatti)
    print("\nChe ne dici di: " + scelta.upper() + "?")
    
    risposta = input("Ti va bene? (si/no): ")

    if risposta.lower() == "si":
        print("Evviva! Buon appetito!")
        soddisfatto = True
    else:
        piatti.remove(scelta)
        print("Ok, tolgo " + scelta + " dalla lista...")