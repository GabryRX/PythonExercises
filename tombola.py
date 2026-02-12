import random
import ulm
import os
def menu():
    print('Benvenuti nel gioco della tombola.')
    print('Per giocare inserisci qualsiasi cosa.')
    print('Quando qualcuno fa tombola inserisci T e il gioco termina.')
    print()
def segna_numero(s,m):
    for i in range(len(m)):
        for j in range(len(m[i])):
            if m[i][j]==s:
                s='('+str(s)+')'
                m[i][j]=s
                return m
l=list(range(1,91))
m=[list(range(1,11)),list(range(11,21)),list(range(21,31)),list(range(31,41)),
   list(range(41,51)),list(range(51,61)),list(range(61,71)),list(range(71,81)),
   list(range(81,91))]
menu()
ulm.stampa_matrice_incolonnata(m,4)
run=True
while run:
    c=input()
    os.system('cls')
    menu()
    if c=='T':
        run=False
#Estrai numero:
    s=random.choice(l)
    l.remove(s)
    print('Numero estratto:',s)
    print()
#Fine
    segna_numero(s,m)
    ulm.stampa_matrice_incolonnata(m,4)
    if l==[]:
        run=False
