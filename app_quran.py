from flask import Flask, render_template, url_for
import json, os, sys


def resource_path(relative_path):
    """Dapatkan path file/folder saat exe PyInstaller"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

app = Flask(__name__,
            template_folder=resource_path("templates"),
            static_folder=resource_path("static"))

folder = resource_path("data_surat")
dataSurats = os.listdir(folder)
dataSurats = sorted(dataSurats, key=lambda x:int(x.split(".")[0]))

@app.route("/")
def indeks():
    with open(resource_path("surat.json"), "rb") as f:
        file = json.loads(f.read().decode())

    return render_template(
        "main.html",
        data=file['data']
    )

@app.route("/detail-surat/<int:id>")
def detailSurat(id):
    if len(dataSurats) == id:
        return "<script>alert('Indeks Out')</script>"
    
    with open(f"{folder}/{dataSurats[id]}", "rb") as f:
        data = json.loads(f.read().decode())

    return render_template(
        "detailSurat.html",
        data=data["data"]
    )

@app.route("/asmaul-husna/")
def asmaul_husna():
    with open(resource_path("asmaul_husna/asmaul-husna.json"), "rb") as f:
        data = json.loads(f.read().decode())
    return render_template("asmaulHusna.html", data=data["data"])

@app.route("/doa/")
def doa():
    path = resource_path("list_doa")
    files = os.listdir(path)
    files = sorted(files, key=lambda x:int(x.split(".")[0]))

    grup = {}

    for data in files:
        with open(f"{path}/{data}", "rb") as f:
            dat = json.loads(f.read().decode())
            if dat["data"]["grup"] not in grup:
                grup[dat["data"]["grup"]] = []
            grup[dat["data"]["grup"]].append(dat["data"])

    return render_template("doa.html", grup=grup)

@app.route("/detail-doa/<string:key>")
def detailDoa(key):
    path = resource_path("list_doa")
    files = os.listdir(path)
    files = sorted(files, key=lambda x:int(x.split(".")[0]))

    grup = {}

    for data in files:
        with open(f"{path}/{data}", "rb") as f:
            dat = json.loads(f.read().decode())
            if dat["data"]["grup"] not in grup:
                grup[dat["data"]["grup"]] = []
            grup[dat["data"]["grup"]].append(dat["data"])

    return render_template("detailDoa.html", key=key, data=grup[key])

@app.route("/history/")
def history():
    return render_template("history.html")

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)