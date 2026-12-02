import random
import time

print("=" * 40)
print("❤️  MCHEZO WA NANI ANAKUPENDA? ❤️")
print("=" * 40)
print("")

jina_lako = input("Andika jina lako: ")
jina_lake = input("Andika jina la mpenzi wako: ")

print("")
print(f"Inapima mapenzi ya {jina_lako} na {jina_lake}...")
time.sleep(1)
print("Inahesabu midundo ya moyo... 💓")
time.sleep(1)
print("Inaangalia kama anawaza kukuhusu... 👀")
time.sleep(1)

# Tunatumia majina kutengeneza namba ambayo haibadiliki kila mara
jumla = 0
for herufi in (jina_lako.lower() + jina_lake.lower()):
    jumla += ord(herufi)

random.seed(jumla)
asilimia = random.randint(55, 99)

print("")
print("=" * 40)
print(f"💘 {jina_lako.upper()} ❤️ {jina_lake.upper()}")
print(f"MAPENZI YENU NI: {asilimia}%")
print("=" * 40)

if asilimia >= 90:
    print("WOW! 😍🔥 Nyie ni soulmate! Mnafaa kuoana kesho!")
    print("Hakuna wa kuwatenganisha!")
elif asilimia >= 75:
    print("HONGERE! 🥰 Mapenzi yenu ni ya kweli kabisa!")
    print("Mpendane hivyo hivyo, msiachane!")
elif asilimia >= 60:
    print("Safi sana 😊 Mnapendana, lakini mzembe kidogo.")
    print("Mtumie meseji sasa umwambie unampenda!")
else:
    print("Hmmm... 😏 Mapenzi yapo lakini bado kidogo.")
    print("Mjaribu kumtongoza zaidi leo!")

print("")
print("Tuma screenshot hii kwa mpenzi wako umuonyeshe! 📸")