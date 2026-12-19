#Stampare un testo a schermo
print ("Hello, World!")

#se mettiamo un numero senza virgolette su una variabile python lo inerpreterà come numero aritmetico, rendendo le operazioni risolvibili
one = (1)
two = (2)
#Variabile tre creata dalla variabile uno + due
three= one + two
print (three)

#variabile hello
hello = ("Hello")
#variabile world
world = ("World")
#insieme delle due variabili comn uno spazio in mezzo ""
helloworld = hello + "" + world
#stampiamo hellorold
print (helloworld)

#Possiamo creare due variabili in una sola riga
a, b = (1), (2)
#E stampare tutte e due o solo una
print (a, b)
print (a)

#if, else
if a == (1):
    print ("yes it is :)")
else:
    print ("no :(")

#Liste
lista = []
#Creiamo le varie categorie
lista.append("Carota")
lista.append("Arancia")
lista.append("Fragola")
lista.append("Cibo_Gatto")
#i numeri stampano la lista in base al suo ordine (es. NOMELISTA[0] stamperà il primo punto della lista)
print (lista[0])
print (lista [3])
print (lista[2])
print (lista [1])
#Oppure stampiamo tutto insieme, x indica ogni elemento nella lista
for x in lista:
    print (x)

#Lista 2
SecondaLista = ("Pomodoro", "Banana", "Kiwi")
print (SecondaLista)

#Operazioni matematiche
operazione = 1 + 2 * 3 / 4
print (operazione)

#Per trovare il resto su una divisione si usa %
resto = 11 % 3
print (resto)

#Per elevare alla potenza un numero si usa **
numero_alla_ptenza= 7**2
print (numero_alla_ptenza)

#Per scrivere un testo più volte possiamo usare *
testo_lungo = ("Ciao") * 10
print (testo_lungo)

#Possiamo anche fare operazioni con le liste
numeri_dispari = [1, 3, 5, 7, 9]
numeri_pari = [2, 4, 6, 8, 10]
Numeri_totali = numeri_pari + numeri_dispari
print (Numeri_totali)

#O se vogliamo fare operazioni con le liste .append
numeri_pari = []
numeri_pari.append(2)
numeri_pari.append(4)
numeri_pari.append(6)

numeri_dispari = []
numeri_dispari.append(1)
numeri_dispari.append(3)
numeri_dispari.append(5)

numeri = numeri_pari + numeri_dispari

print (numeri)

#Input dell'utente con numeri senza virgola
variabile = int(input())

#Input dell'utente con numeri con la virgola
variabile2= float(input())

#Creare un loop: Per creare un programma che va avanti finché non accade qualcosa (in questo caso finche il numero non arriva a 5) useremo while True:

while True:
    print(i)
    i = i + 1
#break serve per dire al programma che quando quella azione accade deve fermarsi
    if i == 5:
        break

