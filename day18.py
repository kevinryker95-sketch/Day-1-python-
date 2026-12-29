Seri da macha, *Day 18 full recap* orey flow la paathudalam 🔥

Day 18 topic: *`_args` and `*kwargs`__
Adhaavadhu, function ku *ethana value venalum* kudukaalam.

1. Oru star `_` - `=` illaadhadhu
def kootu_ellam(*numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total

print(kootu_ellam(10, 5))       # 15
print(kootu_ellam(10, 5, 20))   # 35
- `10, 5, 20` la `=` illa da
- Ellaam *tuple dabba* la poirum: `(10, 5, 20)`
- 2 kuduthalum, 10 kuduthalum error varadhu

`"Tea", "Vadai"` kuduthalum oru star dhaan da, yen na angayum `=` illa.

2. Rendu star `**` - `=` irukkuradhu
def details(**info):
    print(info)

details(name="Gokul", age=19)
details(name="Gokul", age=19, course="Python")
Output:
{'name': 'Gokul', 'age': 19}
{'name': 'Gokul', 'age': 19, 'course': 'Python'}
- `name="Gokul"` la `=` irukku da
- Ellaam *dictionary dabba* la poirum
- `age=19` number dhaan, aana `=` irukkuradhaala rendu star dhaan

> *Number ah, pera nu paakadha da. `=` irukka nu paaru.*

3. Rendum serndhu vandha
def details(*a, **b):
    print(a)
    print(b)

details("Gokul", "Python", age=19, city="Tiruvannamalai")
Output:
('Gokul', 'Python')
{'age': 19, 'city': 'Tiruvannamalai'}
Rule: *Oru star modhala, rendu star pinnadi.* Order maathuna error da.

4. `return` vs `print`

- *`print`* = Screen la kaattu mattum dhaan
- *`return`* = Answer ah kai la kodu, adha vechu vera velai seiyalam

`return` ku badhila `print` potta, veliya `None` varum da. Yen na function edhuvum thirumba tharala.

Oru line recap da

> *`_` = `=` illa, tuple dabba*
> *`*` = `=` irukku, dictionary dabba_*

Ippo final test da, idhukku enna star poduva?
student("Gokul", tamil=90, english=80)