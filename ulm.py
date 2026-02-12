import random

def prodotto_vettore_scalare(vettore,scalare):
    ret = []
    for valore in vettore:
        ret.append(valore * scalare)
    return ret

def prodotto_matrice_scalare(matrice,scalare):
    n_righe = len(matrice)
    n_colonne = len(matrice[0])
    risultato = costruisci_matrice_zeri(n_righe,n_colonne)
    for i in range(n_righe):
        for j in range(n_colonne):
            risultato[i][j] = matrice[i][j] * scalare
    return risultato

def prodotto_matrici(A,B):
    n = len(A)
    m = len(A[0])
    p = len(B[0])
    risultato = costruisci_matrice_zeri(n, p)
    for i in range(n):
        for j in range(p):
            elem_i_j = 0
            for k in range(m):
                elem_i_j += A[i][k] * B[k][j]
            risultato[i][j] = elem_i_j
    return risultato
    #alternativa:
    #n = len(A)
    #p = len(B[0])
    #risultato = costruisci_matrice_zeri(n, p)
    #for i in range(n):
    #    for j in range(p):
    #        risultato[i][j] = prodotto_scalare(copia_riga(A,i),copia_colonna(B,j))
    #return risultato

def prodotto_scalare(vettore_1,vettore_2):
    s = 0
    for i in range(len(vettore_1)):
        s += vettore_1[i] * vettore_2[i]
    return s

def somma(vettore_1,vettore_2):
    ris = [0] * len(vettore_1)
    for i in range(len(vettore_1)):
        ris[i] = vettore_1[i] + vettore_2[i]
    return ris

def e_quadrata(M):
    return len(M) == len(M[0])

def e_nulla(M):
    n_righe = len(M)
    n_colonne = len(M[0])
    for i in range(n_righe):
        for j in range(n_colonne):
            if M[i][j] != 0:
                return False
    return True

def e_diagonale(M):
    if not e_quadrata(M):
        return False
    dim = len(M)
    for i in range(dim):
        for j in range(dim):
            if i != j and M[i][j] != 0:
                return False
    return True

def e_scalare(M):
    if not e_diagonale(M):
        return False
    valore = M[0][0]
    for i in range(1,len(M)):
        if M[i][i] != valore:
            return False
    return True

def e_simmetrica(M):
    if not e_quadrata(M):
        return False
    dim = len(M)
    for i in range(dim-1):
        for j in range(i+1,dim):
            if M[i][j] != M[j][i]:
                return False
    return True
    #alternativa:
    #if not e_quadrata(M):
    #    return False
    #MT = trasposta(M)
    #return matrici_uguali(M,MT)


def e_identita(M):
    if not e_quadrata(M):
        return False
    dim = len(M)
    for i in range(dim):
        for j in range(dim):
            if i != j and M[i][j] != 0 or i == j and M[i][j] != 1:
                return False
    return True
    #alternativa:
    #if not e_diagonale(M):
    #    return False
    #for i in range(len(M)):
    #    if M[i][i] != 1:
    #        return False
    #return True

def somma_diagonale_principale(M):
    s = 0
    for i in range(len(M)):
        s += M[i][i]
    return s

def somma_diagonale_secondaria(M):
    s = 0
    for i in range(len(M)):
        s += M[i][len(M)-1-i]
    return s

def trasposta(M):
    n_righe_M = len(M)
    n_colonne_M = len(M[0])
    MT = costruisci_matrice_zeri(n_colonne_M, n_righe_M)
    for i in range(n_righe_M):
        for j in range(n_colonne_M):
            MT[j][i] = M[i][j]
    return MT

def matrici_uguali(M1,M2):
    n_righe_M1 = len(M1)
    n_colonne_M1 = len(M1[0])
    n_righe_M2 = len(M2)
    n_colonne_M2 = len(M2[0])
    if n_righe_M1 != n_righe_M2 or n_colonne_M1 != n_colonne_M2:
        return False
    for i in range(n_righe_M1):
        for j in range(n_colonne_M1):
            if M1[i][j] != M2[i][j]:
                return False
    return True

def liste_uguali(L1,L2):
    if len(L1) != len(L2):
        return False
    for i in range(len(L1)):
        if L1[i] != L2[i]:
                return False
    return True

def copia_matrice(M):
    risultato = []
    for riga in M:
        risultato.append(riga[:])
    return risultato

def elimina_riga(M, i):
    del M[i]

def elimina_colonna(M, j):
    for i in range(len(M)):
        del M[i][j]

def copia_riga(M,i):
    return M[i][:]

def copia_colonna(M,j):
    risultato = []
    for riga in M:
        risultato.append(riga[j])
    return risultato

def scambia_righe(M, i1, i2):
    t = M[i1]
    M[i1] = M[i2]
    M[i2] = t

def scambia_colonne(M, j1, j2):
    for i in range(len(M)):
        t = M[i][j1]
        M[i][j1] = M[i][j2]
        M[i][j2] = t

def prodotto_matrice_vettore(M,V):
    risultato = []
    for riga in M:
        nuovo_elemento = prodotto_scalare(riga,V)
        risultato.append(nuovo_elemento)
    return risultato

######## INIZIO FUNZIONI DI COSTRUZIONE ########

def costruisci_matrice(n_righe, n_colonne, valore):
    risultato = []
    for i in range(n_righe):
        riga = [valore] * n_colonne
        risultato.append(riga)
    return risultato

def costruisci_matrice_quadrata(ordine, valore):
    return costruisci_matrice(ordine,ordine,valore)

def costruisci_matrice_zeri(n_righe, n_colonne):
    return costruisci_matrice(n_righe,n_colonne,0)

def costruisci_matrice_quadrata_zeri(ordine):
    return costruisci_matrice_zeri(ordine, ordine)
    # alternativa: return costruisci_matrice_quadrata(ordine, 0)

def costruisci_matrice_identita(ordine):
    risultato = costruisci_matrice_quadrata_zeri(ordine)
    for i in range(ordine):
        risultato[i][i] = 1
    return risultato

def costruisci_matrice_valori_casuali(n_righe,n_colonne,max_valore):
    risultato = costruisci_matrice_zeri(n_righe, n_colonne)
    for i in range(n_righe):
        for j in range(n_colonne):
            risultato[i][j] = random.randint(0,max_valore)
    return risultato

def costruisci_matrice_quadrata_valori_casuali(ordine,max_valore):
    return costruisci_matrice_valori_casuali(ordine,ordine,max_valore)

######## FINE FUNZIONI DI COSTRUZIONE ########
        
######## INIZIO FUNZIONI DI INPUT-OUTPUT ########

def leggi_lista_int_lunghezza(n):
    ret = []
    for i in range(n):
        v = int(input("Inserisci l'elemento di indice "+str(i)+":"))
        ret.append(v)
    return ret

def leggi_lista_int():
    n = int(input('Lunghezza:'))
    return leggi_lista_int_lunghezza(n)

def leggi_lista_float_lunghezza(n):
    ret = []
    for i in range(n):
        v = float(input("Inserisci l'elemento di indice "+str(i)+":"))
        ret.append(v)
    return ret

def leggi_lista_float():
    n = int(input('Lunghezza:'))
    return leggi_lista_float_lunghezza(n)

def leggi_matrice_int_dimensioni(nr,nc):
    matrice = []
    for i in range(nr):
        print('-- Riga '+str(i)+' --')
        riga = leggi_lista_int_lunghezza(nc)
        matrice.append(riga)
    return matrice

def leggi_matrice_int():
    r = int(input('Numero righe = '))
    c = int(input('Numero colonne = '))
    return leggi_matrice_int_dimensioni(r,c)

def leggi_matrice_float_dimensioni(nr,nc):
    matrice = []
    for i in range(nr):
        print('-- Riga '+str(i)+' --')
        riga = leggi_lista_float_lunghezza(nc)
        matrice.append(riga)
    return matrice

def leggi_matrice_float():
    r = int(input('Numero righe = '))
    c = int(input('Numero colonne = '))
    return leggi_matrice_float_dimensioni(r,c)

def stampa_matrice(m):
    for riga in m:
        print(riga)
        
def stampa_matrice_incolonnata(matrice,n_cifre):
    for riga in matrice:
        for elemento in riga:
            print(str(elemento).rjust(n_cifre+1), end='')
        print()

def scrivi_lista_su_file(lista,nome_file):
    f = open(nome_file,'w')
    f.write(str(lista[0]))
    for n in lista[1:]:
        f.write(','+str(n))
    f.close()

def leggi_lista_interi_da_file(nome_file):
    f = open(nome_file,'r')
    risultato = []
    linea = f.readline()
    valori = linea.split(',')
    for x in valori:
        risultato.append(int(x))
    f.close()
    return risultato

def scrivi_matrice_su_file(matrice,nome_file):
    f = open(nome_file,'w')
    for riga in matrice:
        f.write(str(riga[0]))
        for n in riga[1:]:
            f.write(','+str(n))
        f.write('\n')
    f.close()

def leggi_matrice_interi_da_file(nome_file):
    risultato = []
    f = open(nome_file,'r')
    for linea in f:
        riga = []
        valori = linea.split(',')
        for x in valori:
            riga.append(int(x))
        risultato.append(riga)
    f.close()
    return risultato

######## FINE FUNZIONI DI INPUT-OUTPUT ########
