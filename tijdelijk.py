from helper import decoreer

def print_aanbieding():
    prijzen = {
        "aardbei" : "3",
        "vanille" : "4",
        "chocolade" : "5"
    }
    value = (prijzen["aardbei"]) 
    aanbieding = float(value) * 0.8

    reclame_tekst=f"Vandaag in de aanbieding: vanille-ijs, 1 liter - slechts €{aanbieding}"
    reclame_tekst2 = reclame_tekst[:62]
    reclame_tekst3 = reclame_tekst2.upper()
    reclame_tekst4 = reclame_tekst3.split()

    for e1 in reclame_tekst4:
        if len(e1) > 4: e1 = e1.upper()
        if len(e1) < 5: e1 = e1.lower()
        print(e1)

decoreer("Aanbieding")
print_aanbieding()














