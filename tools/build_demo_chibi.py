"""Rakit demo/chibi.html dari templat, lembar sprite Raka dan Hana, serta latar Asakusa."""
import base64, json
from pathlib import Path
R = Path(__file__).resolve().parent.parent; BG = R/"assets/backgrounds/asakusa"
def uri(p): return "data:image/png;base64,"+base64.b64encode(p.read_bytes()).decode()
def tokoh(nama):
    d = R/f"assets/characters/{nama.lower()}_chibi"; f = f"{nama.lower()}_chibi"
    return {"name": nama, "meta": json.loads((d/f"{f}.json").read_text()), "src": uri(d/f"{f}_sheet.png")}
latar = json.loads((BG/"asakusa.json").read_text())
for l in latar["layers"]: l["src"] = uri(BG/l.pop("file"))
latar["props"]["src"] = uri(BG/latar["props"].pop("file"))
ui = R/"assets/ui/popup"; popup = json.loads((ui/"popup.json").read_text())
for q in popup["windows"]+list(popup["prompts"].values())+popup["story"]+[popup[k] for k in ("items", "held", "bag", "notes", "bagButtons", "counts", "storyTitle")]: q["src"] = uri(ui/q.pop("file"))
t = (R/"demo/chibi_template.html").read_text()
for k, v in (("CHARS", [tokoh("Raka"), tokoh("Hana")]), ("LATAR", latar), ("POPUP", popup)): t = t.replace(f"/*{k}*/", json.dumps(v))
(R/"demo/chibi.html").write_text(t)
