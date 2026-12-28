Okay da macha, Day 17 ah piece piece ah odachu solluren da 🔥

Nethu Day 16 la `return` la value ah kaiyila vaanginom la, inniki adha enga use panna mudiyum, enga mudiyadhu nu paakrom da!

# DAY 17 - SCOPE + ARGUMENTS
name = "Gokul"

def vanakkam():
    msg = "Vanakkam da!"
    print(msg)
    print(name)

vanakkam()
print(name)
1. SCOPE na enna da?

Scope na - *Variable oda uyir enga varaikum iruku* nu artham da.

*a) GLOBAL - Velila irukura aalu*

`name = "Gokul"` - Idhu function ku velila iruku la?
Idhu *Global* da. Idha function kulla, velila, enga venalum use pannalam da.

Adhaala dhaan `vanakkam()` kulla `print(name)` work aachu, velila `print(name)` um work aachu.

*b) LOCAL - Function kulla mattum irukura aalu*

`msg = "Vanakkam da!"` - Idhu function kulla iruku la?
Idhu *Local* da. Idhu function kulla mattum dhaan uyir oda irukum.

Function mudinjadhum, `msg` sethru pochu da. Velila poi `print(msg)` nu potta, Python kekum "msg na yaaru da?" nu - Error dhaan varum!

*Oru line la:*
> Global = Ooru full ah theriyum
> Local = Veetukulla mattum theriyum

2. ARGUMENTS - 3 Types da
a) Normal - Order ah kudukanum
def kootu(a, b):
    return a + b
print(kootu(10, 5)) # 15

b) Default - Nee marandha kooda adhuve eduthukum
def vanakkam2(name="Macha"):
    return f"Vanakkam da {name}!"

print(vanakkam2()) # Vanakkam da Macha!
print(vanakkam2("Gokul")) # Vanakkam da Gokul!

c) Keyword - Peru solli kudutha order kooda maara pannalam
def details(name, age):
    return f"{name} ku {age} vayasu"
print(details(age=19, name="Gokul"))
*Default* la nee value kudukaama `vanakkam2()` nu koopta kooda, adhu thanaave `"Macha"` nu eduthukum da. Semma easy la?

*Keyword* la `age=19, name="Gokul"` nu peru solli kuduthom la, adhunaala order maari irundhalum Python confuse aagadhu da.

Ippo Day 17 clear ah da macha?

Sollu da, inniki Day 17 oda task ah - oru chinna program nee ezhudhi paakalama da?