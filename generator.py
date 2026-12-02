def countdown(n):
    while n>=0:     #opakuje se dokud je n alespon nula
        yield n     #preda aktualni cislo cyklu for a postavi funkci na tamto radku
        n-=1

for cislo in countdown(3):
    print(cislo)



