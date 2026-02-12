print('----------------------------------------')
print('===== Data di nascita dal codice fiscale =====')
print('Inserisci il codice fiscale:')
cf = input()
if len(cf) != 16:
    cf = input('Codice fiscale errato. Riavviare il programma')
else:
#MESE
    if cf[8]=='a':
        mese='Gennaio'
    elif cf[8]=='b':
        mese='Febbraio'
    elif cf[8]=='c':
        mese='Marzo'
    elif cf[8]=='d':
        mese='Aprile'
    elif cf[8]=='e':
        mese='Maggio'
    elif cf[8]=='h':
        mese='Giugno'
    elif cf[8]=='l':
        mese='Luglio'
    elif cf[8]=='m':
        mese='Agosto'
    elif cf[8]=='p':
        mese='Settembre'
    elif cf[8]=='r':
        mese='Ottobre'
    elif cf[8]=='s':
        mese='Novembre'
    elif cf[8]=='t':
        mese='Dicembre'
#ANNO
    anno=int(cf[6:8])
    if anno>=20:
        anno=anno+1900
    else:
        anno=anno+2000
#GIORNO E RISULTATO
    giorno=int(cf[9:11])
    if giorno<=31 and giorno>=1:
        print('Sei M')
        print('Sei nato il:',giorno,'-',mese,'-',anno)
    elif giorno>=41:
        giorno=giorno-40
        print('Sei F')
        print('Sei nato il:',giorno,'-',mese,'-',anno)