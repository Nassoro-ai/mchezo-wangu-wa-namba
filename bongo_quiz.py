import time

print("=" * 40)
print("🔥 BONGO QUIZ - WEWE NI MSHABIKI WA KWELI? 🔥")
print("=" * 40)
print("")

jina = input("Andika jina lako: ")
print(f"Karibu {jina}! Tuanze!")
print("")

alama = 0

maswali = [
    ("1. Diamond Platnumz anaitwa nani kwa jina lake la kweli?\n a) Naseeb Abdul\n b) Rajab Abdul\n c) Juma Mussa\nJibu lako (a/b/c): ", "a"),
    ("2. Zuchu ni mtoto wa nani?\n a) Diamond\n b) Khadija Kopa\n c) Mwanaidi Shishi\nJibu lako: ", "b"),
    ("3. Yanga inaitwa jina gani la utani?\n a) Mnyama\n b) Wananchi\n c) Wekundu wa Msimbazi\nJibu lako: ", "b"),
    ("4. Simba SC inacheza uwanja gani nyumbani?\n a) Benjamin Mkapa\n b) Azam Complex\n c) CCM Kirumba\nJibu lako: ", "a"),
    ("5. Wimbo gani ni wa Zuchu na Diamond?\n a) Cheche\n b) Sukari\n c) Komasava\nJibu lako: ", "c"),
    ("6. Nani ni mfalme wa Bongo Fleva?\n a) Harmonize\n b) Diamond Platnumz\n c) Alikiba\nJibu lako: ", "b"),
]

for swali, jibu_sahihi in maswali:
    jibu = input("\n" + swali).lower().strip()
    if jibu == jibu_sahihi:
        print("✅ SAHIHI! Wewe ni M-bongo kweli!")
        alama += 1
    else:
        print(f"❌ Sio sahihi! Jibu sahihi ni {jibu_sahihi.upper()}")
    time.sleep(0.5)

print("")
print("=" * 40)
print(f"{jina.upper()}, UMEPATA {alama} / 6")
print("=" * 40)

if alama == 6:
    print("🏆 WEWE NI RAIS WA BONGO! Unajua kila kitu!")
elif alama >= 4:
    print("🔥 WEWE NI MSHABIKI MKUBWA! Karibu umemaliza!")
elif alama >= 2:
    print("😅 Unajaribu, lakini bado unahitaji kusikiliza nyimbo zaidi!")
else:
    print("😂 Wewe unatoka wapi? Unahitaji kuhamia Bongo haraka!")

print("")
print("Tuma screenshot kwa rafiki yako, muone kama anakushinda! 📸")o