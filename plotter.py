import matplotlib.pyplot as plt
import random

tittel = ""
xakse = ""
yakse = ""
datapunktx = []
datapunkty = []

def datapunkter():
    global datapunktx, datapunkty
    x = 0
    y = 0
    try:
        n
    except NameError:
        n = 0
    while (x != "stopp" and y != "stopp"):
        print("Legg inn datapunkt " + str(n) + ". For å stoppe skriv 'stopp'")
        x = input("x = ")
        if (x != "stopp"):
            y = input("y = ")
        if (x != "stopp" and y != "stopp"):
            n = n + 1
            x = float(x)
            y = float(y)
            datapunktx.append(x)
            datapunkty.append(y)
            print(datapunktx)
            print(datapunkty)

def innstillinger():
    global tittel, xakse, yakse
    valg = input("Hva ønsker du å nytt navn? (tittel, x-akse, y-akse) eller gå (tilbake): ")
    while valg != "tilbake":
        if valg == "tittel":
            tittel = input("Oppgi tittel: ")
        if valg == "x-akse":
            xakse = input("Oppgi x-akse navn: ")
        if valg == "y-akse":
            yakse = input("Oppgi y-akse navn: ")
        valg = input("Hva ønsker du å nytt navn? (tittel, x-akse, y-akse) eller gå (tilbake): ")

def skrive_til_fil():
    global tittel, xakse, yakse, datapunktx, datapunkty
    filnavn = input("Skriv inn filnavn")
    try:
        fil = open(filnavn, "w")
        fil.write(tittel)
        fil.write("\n")
        fil.write(xakse)
        fil.write("\n")
        fil.write(yakse)
        fil.write("\n")
        datapunktxstring = map(str, datapunktx)
        datapunktystring = map(str, datapunkty)
        seperator = ", "
        xstreng = seperator.join(datapunktxstring)
        ystreng = seperator.join(datapunktystring)
        fil.write(xstreng)
        fil.write("\n")
        fil.write(ystreng)
    except:
        print("ERROR")

def lese_fra_fil():
    global tittel, xakse, yakse, datapunktx, datapunkty
    filnavn = input("Skriv inn filnavn")
    try:
        fil = open(filnavn, "r")
        tittel = fil.readline()
        xakse = fil.readline()
        yakse = fil.readline()
        xstreng = fil.readline()
        ystreng = fil.readline()
        seperator = ", "
        datapunktxstring = list(xstreng.split(seperator))
        datapunktystring = list(ystreng.split(seperator))
        datapunktx = [float(i) for i in datapunktxstring]
        datapunkty = [float(i) for i in datapunktystring]
        print(datapunktx)
        print(datapunkty)
    except:
        print("ERROR")

def tilfeldige_datapunkter():
    n = input("Hvor mange tilfeldige datapunkter skal legges inn?")
    minimumx = input("Minimumverdi for x?")
    maksimumx = input("Maksimummverdi for x?")
    minimumy = input("Minimumverdi for y?")
    maksimumy = input("Maksimummverdi for y?")
    try:
        n = int(n)
        minimumx = int(minimumx)
        maksimumx = int(maksimumx)
        minimumy = int(minimumy)
        maksimumy = int(maksimumy)
    except:
        print("ERROR")
    i = 0
    while n > i:
        i = i + 1
        x = random.randint(minimumx, maksimumx)
        y = random.randint(minimumy, maksimumy)
        datapunktx.append(x)
        datapunkty.append(y)

def hoved_funksjon():
    global tittel, xakse, yakse, datapunktx, datapunkty
    svar = input("Vil du lage ny graf eller lese fra fil?")
    if svar == "lese":
        lese_fra_fil()
    valg = input("Hva ønsker du å gjøre? (data, innstillinger, tilfeldig, lagre, avslutte)")
    while valg != "avslutte":
        if valg == "data":
            datapunkter()
        elif valg == "innstillinger":
            innstillinger()
        elif valg == "lagre":
            skrive_til_fil()
        elif valg == "tilfeldig":
            tilfeldige_datapunkter()
        valg = input("Hva ønsker du å gjøre? (data, innstillinger, tilfeldig, lagre, avslutte)")
        
    plt.plot(datapunktx, datapunkty)
    plt.title(tittel)
    plt.xlabel(xakse)
    plt.ylabel(yakse)
    plt.show()

hoved_funksjon()