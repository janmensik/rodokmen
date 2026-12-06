#!/usr/bin/env python3
"""Jednotná struktura údajů o osobě – společná pro web (export_web.py), strom (tree_chart.py) i kontroly.

Osoba v data/osoby.py (P[k]) i člen boční větve (SIDE[...]["vetev"], jeho "manzel" a "deti") mají stejná pole:
  n      jméno
  y      roky pro přehledy: "* 1895", "1890–1944", "asi 1720–1785", "1857 – po 1914", "† před 1888", nic → ""
  f      životní události v tomto pořadí:  "* <datum> <místo>"   narození
                                           "× <datum> <místo> <manžel/ka>"   sňatek (i víc)
                                           "† <datum> <místo>"   úmrtí
         a za nimi ostatní volné údaje (původ rodičů, poznámky), např. "syn Martina Havla a Magdaleny Dolanské"
  roz    rodné příjmení ženy (jen když se liší od příjmení ve jméně)
  zam    povolání / postavení ("zámečník", "mistr krejčovský", "lékařka")
  bydl   bydliště ("Staré Ransko čp. 53", "Libčice nad Vltavou (od roku 2009)")
  puvod  odkud pochází, když se liší od místa narození ("Zemplín (Dúbrava / Šmigovec)")
  pohreb místo pohřbu
  vztah  (jen boční příbuzní) vztah k přímé linii ("bratr Jana")
  deti   (jen osoba 1, když jde o víc sourozenců) seznam dětí se stejnými poli

Starší zápisy (povolání nebo bydliště jako volný text ve "f", "† (pohřeb) …") se čtou dál – jen se zobrazí
mezi „Další údaje“.
"""
import re

DATE_RX = re.compile(r"^((?:asi|kolem|cca|před|po|mezi)\s+)?(\d{1,2}\.\s*\d{1,2}\.\s*)?\d{4}(?:\s*[–-]\s*\d{4})?")
TITLE_ONLY = re.compile(r"^(?:(?:Mgr|Ing|Bc|JUDr|MUDr|PhDr|RNDr|doc|prof|arch|MVDr|PaedDr|Ph\.D)\.?\s*)+$")


def years(y):
    """Roky pro přehledy (chip na stránce osoby, strom, vějíř): „1854–?“, „* 1980“, „† 1888“…"""
    y = (y or "").strip()
    if not y:
        return ""
    if y.lower().startswith("fl."):
        ys = re.findall(r"\d{4}", y)
        return f"fl. {ys[0]}" if ys else y
    ys = re.findall(r"\d{4}", y)
    if not ys:
        return ""

    def qual(t):   # „před 1888“ / „po 1914“ / „≈1720“
        if re.search(r"\bpřed\b", t):
            return "před "
        if re.search(r"\bpo\b", t):
            return "po "
        if re.search(r"(asi|≈|cca|kolem)", t):
            return "≈"
        return ""

    if y.startswith(("?", "†")):   # neznámé narození: ukázat jen úmrtí („? – před 1743“ → „† před 1743“)
        return "† " + qual(y) + ys[-1]

    # Split into birth / death halves on spaced en-dash or " – " or "–†" or "–?" or "–" between two distinct dates
    # Careful: "* cca 1812–1815 – † 13. 2. 1867" has an inner range "1812–1815" and an outer separator " – "
    birth_part, death_part = y, None
    if " – " in y:
        birth_part, death_part = y.split(" – ", 1)
    elif "–" in y:
        left, right = y.split("–", 1)
        # Check if right side is a death part (starts with †, ?, po, před, or a full date, or is > 20 yrs after left)
        lys = re.findall(r"\d{4}", left)
        rys = re.findall(r"\d{4}", right)
        is_birth_uncertainty = (
            y.startswith("*")
            and "†" not in right and "?" not in right
            and not re.search(r"\b(před|po)\b", right)
            and lys and rys and abs(int(rys[-1]) - int(lys[0])) <= 15
        )
        if not is_birth_uncertainty:
            birth_part, death_part = left, right

    if death_part is None:
        # Birth only (or multiple children years separated by commas)
        if y.startswith(("*", "~")):
            segs = [s for s in y.split(",") if re.search(r"\d{4}", s)]
            return ", ".join("* " + qual(s) + re.search(r"\d{4}", s).group() for s in segs)
        return qual(y) + ys[0]

    # Both birth and death sides exist
    bys = re.findall(r"\d{4}", birth_part)
    dys = re.findall(r"\d{4}", death_part)
    b_str = qual(birth_part) + bys[0] if bys else "?"
    dp = death_part.strip()
    if dp == "?" or (not dys and "?" in dp):
        return f"* {b_str}" if birth_part.strip().startswith(("*", "~")) else f"{b_str}–?"
    if not dys:
        return f"* {b_str}" if birth_part.strip().startswith(("*", "~")) else b_str
    dq = qual(death_part)
    if dq in ("před ", "po "):
        return f"{b_str} – {dq}{dys[-1]}"
    return f"{b_str}–{dq}{dys[-1]}"


def split_event(text):
    """„7. 1. 1980 Praha“ → („7. 1. 1980“, „Praha“); „před 29. 5. 1888“ → („před 29. 5. 1888“, „“); „Rumburk“ → („“, „Rumburk“)."""
    text = text.strip()
    m = DATE_RX.match(text)
    if not m:
        return "", text
    return m.group(0).strip(), text[m.end():].strip(" ,")


def event_text(text):
    """Událost pro zobrazení: datum a místo oddělené čárkou („7. 1. 1980, Praha“)."""
    date, place = split_event(text)
    return ", ".join(x for x in (date, place) if x)


def structure(p):
    """Rozloží osobu do pevné struktury pro zobrazení (stejné pořadí a stejná pole u všech osob)."""
    s = dict(birth="", marriages=[], death="", burial=p.get("pohreb", ""), roz=p.get("roz", ""),
             job=p.get("zam", ""), home=p.get("bydl", ""), origin=p.get("puvod", ""), rel=p.get("vztah", ""),
             other=[], kids=[])
    for f in p.get("f", []):
        f = f.strip()
        if f.startswith("† (pohřeb)"):
            s["burial"] = s["burial"] or f[len("† (pohřeb)"):].strip()
        elif re.match(r"^pohřben[ao]?\b", f, re.IGNORECASE) and not s["burial"]:
            s["burial"] = re.sub(r"^pohřben[ao]?\s*", "", f, flags=re.IGNORECASE).strip()
        elif f.startswith(("*", "~")) and not s["birth"]:
            prefix = "křest " if f.startswith("~") else ""
            s["birth"] = prefix + event_text(f[1:])
        elif f.startswith(("×", "∞")):
            s["marriages"].append(f[1:].strip())
        elif re.match(r"^(?:I{1,3}|[1-3])\.\s*[×∞]\s*", f):
            m_ord = re.match(r"^((?:I{1,3}|[1-3])\.)\s*[×∞]\s*(.*)$", f)
            s["marriages"].append(f"{m_ord.group(2).strip()} ({m_ord.group(1)} sňatek)")
        elif f.startswith("†") and not s["death"]:
            s["death"] = event_text(f[1:])
        elif f.startswith("roz. ") and not s["roz"]:
            s["roz"] = f[5:].strip()
        elif f and not TITLE_ONLY.match(f) and not f.startswith("TÁŽ OSOBA"):
            s["other"].append(f)
    for d in p.get("deti", []):
        ds = structure(d)
        s["kids"].append(dict(name=d["n"], birth=ds["birth"], y=d.get("y") or birth_years(d), home=ds["home"]))
    return s


def birth_years(p):
    for f in p.get("f", []):
        if f.strip().startswith(("*", "~")):
            m = re.search(r"\d{4}", f)
            if m:
                return "* " + m.group()
    return ""


def birth_place(p):
    for f in p.get("f", []):
        if f.strip().startswith(("*", "~")):
            return split_event(f.strip()[1:])[1]
    return ""


def all_facts(p):
    """Všechny údaje jako seznam textů (pro mapu míst, hledání a kontroly) – nic se nezahodí."""
    out = list(p.get("f", []))
    for key, label in (("roz", "roz. "), ("zam", ""), ("bydl", ""), ("puvod", "původem "), ("pohreb", "pohřeb ")):
        if p.get(key):
            out.append(label + p[key])
    for d in p.get("deti", []):
        out.append(d["n"] + " (" + "; ".join(all_facts(d)) + ")")
    return out


def card(p):
    """Tři řádky pod jménem na kartě ve stromu – vždy ve stejném pořadí:
    roky · povolání · místo (bydliště, jinak místo narození, jinak původ)."""
    place = p.get("bydl") or birth_place(p) or p.get("puvod", "")
    return years(p.get("y") or birth_years(p)), p.get("zam", ""), place
