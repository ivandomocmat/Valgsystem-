
import random

partier = ["Arbeiderpartiet","Fremskrittspartiet","Høyre","Senterpartiet","Kristelig Folkeparti","Sosialistisk Venstreparti","Venstre","Miljøpartiet De Grønne","Rødt","Fred og rettferdighet – FOR","Partiet DNI","Generasjonspartiet","Partiet Sentrum","Konservativt","Industri- og Næringspartiet","Velferd og innovasjonspartiet","Norgesdemokratene"]

stemmer = {parti: 0 for parti in partier}

print("Vil du (1) stemme selv eller (2) simulere et valg?")
modus = input("Skriv 1 eller 2:")



if modus == "1":

    print("Velkommen til stemmesystemet!")
    print("Du kan stemme på følgende partier:")

    for i, parti in enumerate(partier,start=1):
        print(f"{i}.{parti}")

    
    while True:
        valg = input("Skriv nummeret på partiet du vil stemme på (eller 'q' for å avslutte):")
        if valg.lower() =="q":
            break
        if valg.isdigit():
            valg = int(valg)
            if 1 <=valg <= len(partier):
                valgt_parti =partier[valg -1]
                stemmer[valgt_parti] += 1
                print(f"Du stemmer på {valgt_parti}\n")
            else:
                print("Ugyldig valg, prøv igjen.\n")
        else:
            print("Skriv et tall eller 'q' for å avslutte.\n")

elif modus == "2":

    antall_personer =int(input("Hvor mange personer skal stemme?"))
    for i in range(antall_personer):
        valgt_parti = random.choice(partier)
        stemmer[valgt_parti] +=1
        print(f"Person{i+1} stemte på {valgt_parti}")

    
print("\---Stemmerresultater ---")
total_stemmer =sum(stemmer.values())

if total_stemmer ==0:
    print("Ingen stemmer ble avgitt.")

else:
    for parti, antall in stemmer.items():
        prosent = (antall/total_stemmer) * 100
        print(f"{parti}: {antall} stemmer({prosent:.2f}%)")
    
    vinner = max(stemmer,key=stemmer.get)
    print(f"\n Vinneren av valget er:{vinner} med {stemmer[vinner]} stemmer ({(stemmer[vinner]/total_stemmer)*100:.2f}%)")








