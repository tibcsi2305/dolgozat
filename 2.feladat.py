vizsgaremek = 0
vizsgaremek_max = 55
szakmai = 0
szakmai_max = 65
interaktiv = 0
interaktiv_max = 40

while True:
    vizsgaremek = int(input("Vizsgaremek pontja: "))
    szakmai = int(input("Szakmai vizsga pontja: "))
    interaktiv = int(input("Interaktív vizsga pontja: "))

    list = [vizsgaremek,szakmai,interaktiv]

    osszpontszam = sum(list)

    if (osszpontszam <= 63) or (vizsgaremek/vizsgaremek_max<0.4) or (szakmai/szakmai_max<0.4) or (interaktiv/interaktiv_max<0.4):
        jegy = 1
    elif osszpontszam <= 79:
        jegy = 2
    elif osszpontszam <= 95:
        jegy = 3
    elif osszpontszam <= 127:
        jegy = 4
    else:
        jegy = 5
    print(f"jegy:{jegy}")