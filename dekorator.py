import time         

def zmer_cas(funkce):           
    def obal(*args, **kwargs):
        start=time.time()
        vysledek=funkce(*args, **kwargs)
        konec=time.time()

        print(f"Funkce bezela {konec-start:.4f} s.")
        return vysledek

    return obal 


@zmer_cas                      
def secti(a, b):
    time.sleep(0,2)
    return a+b

print(secti(3, 5))