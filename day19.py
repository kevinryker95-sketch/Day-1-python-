*DAY 19 - `lambda`* da macha 🔥

Bayapadadha, per dhaan pudhusu. Vishayam nee already paathadhu dhaan.

Modhala pazhayadhu paaru da
def kootu(a, b):
    return a + b

print(kootu(10, 5))  # 15
Idhu 2 line function da.

Ippo adhe velai, orey line la
kootu = lambda a, b: a + b

print(kootu(10, 5))  # 15
Avlo dhaan da. *`lambda` na oru line function.*

Piece piece ah odachu paaru da
kootu = lambda a, b: a + b
- *`kootu =`* : Function ku peru vechutom
- *`lambda`* : "Idhu oru chinna function da" nu solludhu, `def` ku badhil
- *`a, b`* : Velila irundhu varra number
- *`:`* : Idhukku apram dhaan velai
- *`a + b`* : Idhu dhaan answer. Inga `return` ezhudha vendaam da, Python eh thirumba kuduthurum

> *`def` la `return` podanum, `lambda` la poda koodadhu.* Adhu dhaan mukkiyam da.

Innum 2 example da
square = lambda x: x * x
print(square(5))   # 25

tea_price = lambda count: count * 10
print(tea_price(3))  # 30
Paathiya da, 3 tea, oru tea 10 rupees, total 30. Orey line la mudinjiduchu.

Eppo use pannanum da?

- *Chinna velai, oru line la mudiyum* na `lambda`
- *Periya velai, pala line varum* na `def`

Full program `day19.py`:
kootu = lambda a, b: a + b
square = lambda x: x * x
tea_price = lambda count: count * 10

print(kootu(10, 5))
print(square(5))
print(tea_price(3))
Output:
15
25
30
Ippo un task da, idha `lambda` la maathu paakalaam:
def kazhi(a, b):
    return a - b