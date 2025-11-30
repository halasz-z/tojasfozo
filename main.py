from HZ_modul import HZ_fuggveny, HZOsztaly

def kerdes():
    return input("Milyen tojást szeretnél főzni? ").strip().lower()

while True:
    valasz = kerdes()
    if valasz not in ["lágy tojás", "kemény tojás"]:
        print("Kizárólag lágy vagy kemény tojás főzés!")
        continue

    ido = HZ_fuggveny(valasz)
    print(f"Főzési idő {ido} perc")
    indit = input("Indítod az órát? ").strip().lower()

    if indit == "igen":
        m = HZOsztaly(ido)
        m.HZ_indit()
        break