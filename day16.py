# DAY 16 - RETURN Full Program

# 1. return use pannura function
# Inga a+b ah calculate panni velila thallidum
def kootu(a, b):
    return a + b

def kazhi(a, b):
    return a - b

def vanakkam_return(name):
    return f"Vanakkam da {name}!"

# 2. Ippo function ah kooptu, badila vaangi variable la save panrom
total = kootu(10, 5)
print("Kootu Result:", total)

difference = kazhi(10, 5)
print("Kazhithal Result:", difference)

# 3. Return aana value ah thirumba use panrom - Idhu dhaan return oda power!
double = total * 2
print("Total Double:", double)

final = total + difference
print("Final Total:", final)

# 4. String return
msg = vanakkam_return("Gokul")
print(msg)
print(msg + " Epdi irukka?")
print(msg + " Saptiya?")

# 5. print vs return difference paakalam
def print_function(a, b):
    print(a + b)  # Paaka mattum mudiyum

def return_function(a, b):
    return a + b  # Vaangi vechikka mudiyum

x = print_function(10, 5)  # Screen la 15 varum, aana x la onnume irukkadhu
print("print function oda value:", x)

y = return_function(10, 5) # Screen la onnume varadhu, aana y la 15 irukku
print("return function oda value:", y)
print("y ah thirumba use panna mudiyum:", y + 100)