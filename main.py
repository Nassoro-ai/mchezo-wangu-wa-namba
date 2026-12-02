import random
namba_siri = random.randint(1, 10)
print("Nimeficha namba kati ya 1 na 10. Una nafasi 3!")

for jaribio in range(3):
    bahati = int(input("Bahatisha: "))
    if bahati == namba_siri:
        print("HONGERA! UMEIBAHATISHA!")
        break
    else:
        print("Sio hiyo, jaribu tena!")
else:
    print("Nafasi zimeisha! Namba ilikuwa " + str(namba_siri))