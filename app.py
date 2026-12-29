import base64, json, mimetypes
from pathlib import Path
import streamlit as st
import tresci

TU = Path(__file__).parent
st.set_page_config(page_title="Dla Ciebie", page_icon="🤍", layout="wide")


def wczytaj_zdjecia():
    """Zdjęcia z folderu 'zdjecia'. Nazwa pliku staje się podpisem."""
    wynik = []
    for plik in sorted((TU / "zdjecia").glob("*")):
        typ = mimetypes.guess_type(plik.name)[0]
        if typ and typ.startswith("image/"):
            dane = base64.b64encode(plik.read_bytes()).decode()
            wynik.append({"src": f"data:{typ};base64,{dane}", "podpis": plik.stem})
    return wynik


def zbuduj_strone():
    """Wkleja treści z tresci.py do szablonu strona.html."""
    dane = {"pin": tresci.PIN, "imie": tresci.IMIE, "od": tresci.NASZ_DZIEN.isoformat(),
            "list": tresci.LIST, "sekret": tresci.SEKRET, "miejsce": tresci.MIEJSCE, "zdjecia": wczytaj_zdjecia()}
    bezpieczne = json.dumps(dane, ensure_ascii=False).replace("<", "\\u003c")
    return (TU / "strona.html").read_text(encoding="utf-8").replace("__DANE__", bezpieczne)


# Ukrywamy interfejs Streamlit i rozciągamy stronę na cały ekran
st.html("""<style>
header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {display:none!important}
.stApp {background:#171331}
iframe {position:fixed; inset:0; width:100vw!important; height:100vh!important; height:100dvh!important; border:0; z-index:999}
</style>""")
st.iframe(zbuduj_strone(), height=800)
