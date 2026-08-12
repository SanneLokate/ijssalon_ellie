from algemene_functies import mijn_functie_2

def aanbieding_1(smaak, prijs, korting):
   aanbieding = prijs - (prijs * korting)
   reclame_tekst = f"Vandaag in de aanbieding: emmertje ijs (1 liter) in de smaak {smaak}, van {prijs} euro, voor {aanbieding} euro"
   return reclame_tekst

def inkomsten_totaal(*inkomsten):
    for bedrag in inkomsten:
        return f"Het totaal van alle inkomsten van deze week is {sum(inkomsten)} euro, waarover {sum(inkomsten)*float(0.09)} euro BTW betaald dient te worden."

def laag_en_hoog(*mijn_lijst):
    for getal in mijn_lijst:
        return min(mijn_lijst), max(mijn_lijst)

def gemiddelde (*mijn_lijst):
    for getal in mijn_lijst:
        return f"De gemiddelde inkomsten deze week zijn {sum(mijn_lijst)/len(mijn_lijst)} euro."

def combinatie(invoer_lijst_2):
    korte_lijst = laag_en_hoog(invoer_lijst_2)
    return mijn_functie_2(korte_lijst)





       
