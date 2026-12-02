import time

print("=" * 45)
print("🙏 PROGRAMU YA HESHIMA KWA WAZAZI 🙏")
print("=" * 45)
print("")

jina_lako = input("Jina lako ni nani? : ")
jina_baba = input("Baba yako anaitwa nani? : ")
jina_mama = input("Mama yako anaitwa nani? : ")

print("")
print("Inaandika barua yako ya heshima...")
time.sleep(1)
print("")

print("=" * 45)
print(f"BARUA KWA {jina_baba.upper()} NA {jina_mama.upper()}")
print("=" * 45)
print(f"""
Wazazi wangu wapendwa {jina_baba} na {jina_mama},

Mimi {jina_lako}, naandika barua hii kuwaambia
nawapenda sana na naweshimu sana.

Asanteni kwa kunilea, kunipeleka shule,
kunitunza nikiwa mgonjwa na kunifundisha maisha.

Nawaahidi nitawasikiliza, nitawasaidia kazi za nyumbani,
na nitafanya bidii ili siku moja niwafurahishe.

Mungu awabariki na awape maisha marefu.

Mwana wenu mpendwa,
{jina_lako}
""")
print("=" * 45)
print("")

print("Sasa tusaidiane kupanga Bajeti ya Nyumbani 🏠")
print("Hii itawasaidia wazazi kupanga pesa vizuri!")
print("")

try:
    mshahara = float(input("Ingiza pesa ya nyumbani kwa mwezi (Tsh): "))
    chakula = float(input("Chakula ni Tsh ngapi? : "))
    kodi = float(input("Kodi ya nyumba ni Tsh ngapi? : "))
    shule = float(input("Ada ya shule ni Tsh ngapi? : "))
    mengine = float(input("Matumizi mengine ni Tsh ngapi? : "))

    jumla = chakula + kodi + shule + mengine
    baki = mshahara - jumla

    print("")
    print("=" * 45)
    print("📊 RIPOTI YA BAJETI YA NYUMBANI")
    print("=" * 45)
    print(f"Pesa iliyoingia: {mshahara} Tsh")
    print(f"Jumla ya matumizi: {jumla} Tsh")
    print(f"Pesa iliyobaki: {baki} Tsh")
    print("")

    if baki > 0:
        print(f"👏 Hongera! Mmebakiwa na {baki} Tsh. Hii mnaweza kuiweka akiba!")
        print("Wazazi watapenda hii!")
    elif baki == 0:
        print("Pesa imetosha sawa sawa. Mnapanga vizuri!")
    else:
        print(f"⚠️ Tahadhari! Mmetumia {abs(baki)} Tsh zaidi. Tujaribu kupunguza matumizi kidogo.")

    print("")
    print(f"Asante {jina_lako} kwa kuwasaidia wazazi kupanga nyumbani! 🙏")
    print("Mungu akubariki!")

except:
    print("Pole, andika namba tu, sio maneno.")
