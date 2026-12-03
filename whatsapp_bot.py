from flask import Flask, request

app = Flask(__name__)

def jibu_gyakie(swali, jina="bhn"):
    swali = swali.lower()
    if "unanipenda" in swali:
        return f"{jina}, nakupenda sanaaah 😍❤️"
    elif "nimechoka" in swali:
        return f"Pole {jina} 😘 Pumzika, mimi niko hapa"
    elif "habari" in swali or "mambo" in swali:
        return f"Poa sana {jina}! GYAKIE AI nipo, umenimiss? 😊"
    elif "nichekeshe" in swali:
        return "Kwani ukiniona tu hucheki? 😂😂"
    else:
        return f"Eeeh {jina} 😏 Niambie zaidi, nakusikiliza..."

@app.route("/whatsapp", methods=["POST"])
def whatsapp():
    # WhatsApp inatuma ujumbe hapa
    ujumbe = request.form.get("Body", "")
    jina = request.form.get("ProfileName", "bhn")
    jibu = jibu_gyakie(ujumbe, jina)
    print(f"{jina}: {ujumbe} -> GYAKIE: {jibu}")
    return f"<Response><Message>{jibu}</Message></Response>"

if __name__ == "__main__":
    app.run(port=5000)
    print("GYAKIE AI yuko tayari kwa WhatsApp!")