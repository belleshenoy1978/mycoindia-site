"""Genus checks with GBIF (cached in data/genus_cache.json), shared by tools/italicize_names.py.
Copied from the mycoasia.org site (tools/fetch_cited_by.py there)."""
import html, json, os, re, sys, time, urllib.parse, urllib.request, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UA = {"User-Agent": "mycoindia-website-build"}


def get(url, tries=3):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            err = e
        except Exception as e:  # network hiccup: retry
            err = e
        time.sleep(2 * (i + 1))
    raise err

GENUS_CACHE = os.path.join(ROOT, "data", "genus_cache.json")
KINGDOMS = ("Fungi", "Plantae", "Protozoa", "Chromista", "Bacteria")
SUFFIX = ("aceae", "ales", "mycetes", "mycota", "mycotina", "ineae", "oideae", "idae")
# Capitalised words that are also genus names but must stay upright (places, common title words)
PLACES = {"india", "china", "asia", "africa", "europe", "america", "japan", "korea", "brazil", "mexico", "turkey",
          "iran", "nepal", "thailand", "pakistan", "philippines", "malaysia", "indonesia", "vietnam", "yunnan",
          "kerala", "sikkim", "assam", "java", "borneo", "sumatra", "ceylon", "burma", "tibet", "mongolia",
          "arabia", "australia", "zealand", "canada", "chile", "peru", "cuba", "taiwan", "bhutan", "laos"}
# English words that can follow a genus name but are not species epithets
EN = {"from", "with", "and", "the", "for", "into", "using", "based", "under", "during", "isolated", "isolate",
      "isolates", "associated", "causing", "against", "species", "strain", "strains", "nov", "sp", "spp", "comb",
      "gen", "complex", "group", "clade", "genus", "genera", "sensu", "var", "subsp", "extract", "extracts",
      "disease", "diseases", "leaves", "roots", "fruits", "mushroom", "mushrooms", "fungi", "fungus", "sequences",
      "populations", "culture", "cultures", "infection", "infections", "pathogen", "pathogens", "spores", "growth",
      "mycelium", "mycelia", "cultivation", "production", "area", "areas", "data", "via", "among", "onto", "new",
      "novel", "plus", "sexual", "asexual", "like", "infecting", "substrates", "substrate", "trees", "plants",
      "seeds", "wood", "litter", "soil", "soils", "rot", "blight", "canker", "cankers", "rust", "smut", "wilt"}
LATIN_END = re.compile(r"[a-z]+(us|a|um|is|ii|ae|i|es|ensis|ense|oides|ata|ana|ica|ina|ella|ula|ens|ans|or|ix|ex)$")


def load_cache():
    try:
        return json.load(open(GENUS_CACHE, encoding="utf-8"))
    except Exception:
        return {}


def gbif(name, rank, kingdom=None):
    q = {"name": name, "rank": rank, "strict": "true"}
    if kingdom:
        q["kingdom"] = kingdom
    time.sleep(0.1)
    return get("https://api.gbif.org/v1/species/match?" + urllib.parse.urlencode(q)) or {}


def is_genus(word, cache):
    """True when GBIF knows `word` as an exact genus of fungi, plants, protists, chromists or bacteria.

    Names shared with an animal genus (Pinus, Astraeus) come back as "multiple equal matches",
    so those are retried within each kingdom."""
    if word not in cache:
        d = gbif(word, "GENUS")
        ok = d.get("matchType") == "EXACT" and d.get("rank") == "GENUS" and d.get("kingdom") in KINGDOMS and d.get("canonicalName") == word
        if not ok and "Multiple" in (d.get("note") or ""):
            for k in KINGDOMS:
                d = gbif(word, "GENUS", k)
                if d.get("matchType") == "EXACT" and d.get("rank") == "GENUS" and d.get("kingdom") == k and d.get("canonicalName") == word:
                    ok = True
                    break
        cache[word] = ok
    return cache[word]


def epithet_ok(word):
    """A lowercase word after a confirmed genus that looks like a Latin epithet, not English."""
    return word not in EN and bool(LATIN_END.match(word))
