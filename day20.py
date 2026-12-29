Seri da, *Day 20 full ah marupadiyum slow ah* paakalaam. Note panniko.

1. lambda - Chinna function

Normal function:
def double(n):
    return n * 2
Adheye oru line la:
lambda n: n * 2
`lambda` ku apram varadhu *input* (`n`), `:` ku apram varadhu *answer* (`n * 2`).

Peru kooda illa da idhuku, adhunaala dhaan idha *anonymous function* nu solluvanga.

---

2. map - Ellathayum maathum
numbers = [1, 2, 3]
result = list(map(lambda n: n * 2, numbers))
print(result)  # [2, 4, 6]
Enna nadakkum na:
1 -> 2
2 -> 4
3 -> 6
List la *evlo irundhucho, avlo dhaan veliya varum*. Aana ellame maari irukum.

Nee names layum panna la:
names = ['gokul', 'arun', 'hari']
result = list(map(lambda name: name.upper(), names))
['GOKUL', 'ARUN', 'HARI']
---

3. filter - Vendiyadha mattum edukkum
marks = [35, 80, 45, 90, 60]
passed = list(filter(lambda n: n >= 50, marks))
print(passed)  # [80, 90, 60]
Inga lambda *True / False* dhaan sollum:
35 >= 50? False -> thookidu
80 >= 50? True -> vechuko
45 >= 50? False -> thookidu
Adhunaala list la 5 irundhuchu, veliya *3 dhaan* vandhuchu.

---

Main difference idhaan da:

- *map* = ellarayum *maathitu* anupum (count same)
- *filter* = condition pass aanavangala mattum *pirichu* anupum (count kammi aagum)

Rendumey kadaisila `list(...)` la dhaan podanum, illana answer theriyadhu.

---

Ippo naan oru kelvi kekuren da, idhuku badhil sollu paakalaam:
numbers = [10, 20, 30]
result = list(map(lambda n: n + 5, numbers))
Idhu run panna enna output varum?