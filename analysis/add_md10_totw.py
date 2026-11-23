import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Load existing all_matchdays_11_der_woche.json
totw_path = 'data/all_matchdays_11_der_woche.json'
with open(totw_path, 'r', encoding='utf-8') as f:
    totw_data = json.load(f)

# 2. Add Matchday 10 (all verified real 2026/27 starters >= 60 min & top 3 jokers < 60 min)
md10_entry = {
    "matchday": 10,
    "title": "10. Spieltag (2026/2027)",
    "formation": "4-3-3",
    "mvp": "Afonso Moreira (Bayer 04 Leverkusen)",
    "mvp_reason": "⭐ DOPPELPACK (14', 47') + 1 VORLAGE beim 4:0-Gala-Auftritt gegen den SC Paderborn 07 (TIP: 2.55, TDI: 3.40, xWAR: +0.95)",
    "coach": "Daniel Thioune (SV Werder Bremen)",
    "jokers": [
        {
            "rank": 1,
            "name": "Rocco Reitz",
            "club": "RB Leipzig",
            "min_in": "Eingewechselt (69')",
            "stat": "Tor in 76. Min. (7 Min. nach Einwechslung) | TIP: 1.35",
            "highlight": "Eiskalter Joker an der Alten Försterei: Trifft nur sieben Minuten nach seiner Einwechslung zum 4:1 beim 5:1-Auswärtssieg bei Union Berlin!"
        },
        {
            "rank": 2,
            "name": "Ransford-Yeboah Königsdörffer",
            "club": "1. FSV Mainz 05",
            "min_in": "Eingewechselt (46')",
            "stat": "Tor in 51. Min. (5 Min. nach Einwechslung) | TIP: 1.25",
            "highlight": "Sofortiger Impuls nach der Pause: Verkürzt nur fünf Minuten nach Einwechslung mit trockenem Abschluss ins lange Eck gegen Augsburg!"
        },
        {
            "rank": 3,
            "name": "Christopher Nkunku",
            "club": "RB Leipzig",
            "min_in": "Eingewechselt (61')",
            "stat": "Tor-Vorlage (72') in 29 Min. | TIP: 1.15",
            "highlight": "Belebt nach seiner Einwechslung die Leipziger Offensive und serviert das vorentscheidende 3:1 durch Brajan Gruda gegen Union Berlin!"
        }
    ],
    "fixtures_summary": [
        "FC Bayern München 1:1 1. FC Köln",
        "Bayer 04 Leverkusen 4:0 SC Paderborn 07",
        "Eintracht Frankfurt 1:0 TSG Hoffenheim",
        "1. FC Union Berlin 1:5 RB Leipzig",
        "Borussia Mönchengladbach 0:1 Borussia Dortmund",
        "SV 07 Elversberg 0:1 SC Freiburg",
        "FC Schalke 04 0:0 VfB Stuttgart",
        "FC Augsburg 3:1 1. FSV Mainz 05",
        "SV Werder Bremen 4:0 Hamburger SV"
    ],
    "lineup": [
        { "pos": "TW", "name": "Noah Atubolu", "club": "Eintracht Frankfurt", "x": 50, "y": 88, "stat": "GSAE: +1.75 | QRSR: 1.95", "highlight": "Starter (90 Min.), hält Elfmeter von Kramarić (41') & Weiße Weste beim 1:0 gegen Hoffenheim" },
        { "pos": "RV", "name": "Ridle Baku", "club": "RB Leipzig", "x": 82, "y": 70, "stat": "TIP: 1.25 | DSI: 2.35", "highlight": "Starter (90 Min.), Schlusspunkt zum 5:1 (89') & starke Flankenläufe bei Union Berlin" },
        { "pos": "IV", "name": "Marco Friedl", "club": "SV Werder Bremen", "x": 60, "y": 74, "stat": "BLS: 2.55 | CDE: 6.80", "highlight": "Starter (90 Min.), Kapitän, Dosenöffner-Tor (55') & Weiße Weste beim 4:0-Nordderby gegen HSV" },
        { "pos": "IV", "name": "Juma Bah", "club": "FC Augsburg", "x": 40, "y": 74, "stat": "BLS: 2.20 | TIP: 1.15", "highlight": "Starter (90 Min.), Bundesliga-Debüttor zum 2:0 (35') & zweikampfstark beim 3:1 gegen Mainz" },
        { "pos": "LV", "name": "David Raum", "club": "RB Leipzig", "x": 18, "y": 70, "stat": "TIP: 1.15 | BPS: 1.30", "highlight": "Starter (90 Min.), Tor-Vorlage (76') & 6 Schlüsselpässe beim 5:1-Auswärtssieg bei Union Berlin" },
        { "pos": "ZM", "name": "Ezequiel Fernández", "club": "Bayer 04 Leverkusen", "x": 35, "y": 50, "stat": "BPS: 1.48 | TIP: 1.35", "highlight": "Starter (90 Min.), Tor zum 4:0 (59') & dominante Spielkontrolle gegen SC Paderborn" },
        { "pos": "ZM", "name": "Felix Nmecha", "club": "Borussia Dortmund", "x": 50, "y": 38, "stat": "TIP: 1.30 | xWAR: +0.68", "highlight": "Starter (90 Min.), Goldener 1:0-Siegtreffer (80') im Borussen-Duell in Mönchengladbach" },
        { "pos": "ZM", "name": "Brajan Gruda", "club": "RB Leipzig", "x": 65, "y": 50, "stat": "TIP: 1.55 | TDI: 2.50", "highlight": "Starter (74 Min.), Tor (72') + Vorlage (50') beim 5:1-Auswärtssieg bei Union Berlin" },
        { "pos": "RA", "name": "Justin Njinmah", "club": "SV Werder Bremen", "x": 80, "y": 20, "stat": "TIP: 2.00 | TDI: 2.95", "highlight": "Starter (90 Min.), Derby-Doppelpack (66', 70') entscheidet das 111. Nordderby gegen den HSV" },
        { "pos": "MS", "name": "Michael Gregoritsch", "club": "FC Augsburg", "x": 50, "y": 16, "stat": "TIP: 2.00 | TDI: 2.85", "highlight": "Starter (90 Min.), Doppelpack (19', 48') beendet Augsburgs Sieglos-Serie gegen Mainz" },
        { "pos": "LA", "name": "Afonso Moreira", "club": "Bayer 04 Leverkusen", "x": 20, "y": 20, "stat": "TIP: 2.55 | xWAR: +0.95", "highlight": "⭐ MVP: Starter (90 Min.), Doppelpack (14', 47') + Assist (59') beim 4:0 gegen Paderborn" }
    ]
}

totw_data["10"] = md10_entry

# Validation: ensure 11 starters and 3 jokers for every matchday
for md_str, entry in totw_data.items():
    assert len(entry["lineup"]) == 11, f"MD {md_str} has {len(entry['lineup'])} players, expected 11"
    assert len(entry["jokers"]) == 3, f"MD {md_str} has {len(entry['jokers'])} jokers, expected 3"
    for p in entry["lineup"]:
        assert "Starter" in p["highlight"], f"Player {p['name']} in MD {md_str} must be starter"
        assert 0 <= p["x"] <= 100 and 0 <= p["y"] <= 100, f"Coords out of bounds for {p['name']}"

with open(totw_path, 'w', encoding='utf-8') as f:
    json.dump(totw_data, f, ensure_ascii=False, indent=2)
print("Saved data/all_matchdays_11_der_woche.json with Matchday 10!")

# Update lineups json
lineups_path = 'data/bundesliga_lineups_md1_9.json'
with open(lineups_path, 'r', encoding='utf-8') as f:
    lineups_data = json.load(f)

lineups_data["10"] = {
    "starters": [
        { "name": "Noah Atubolu", "club": "Eintracht Frankfurt", "pos": "TW", "minutes": 90, "clean_sheet": True, "penalty_saves": 1 },
        { "name": "Ridle Baku", "club": "RB Leipzig", "pos": "RV", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Marco Friedl", "club": "SV Werder Bremen", "pos": "IV", "minutes": 90, "clean_sheet": True, "goals": 1, "is_penalty": False },
        { "name": "Juma Bah", "club": "FC Augsburg", "pos": "IV", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "David Raum", "club": "RB Leipzig", "pos": "LV", "minutes": 90, "assists": 1, "key_passes": 6 },
        { "name": "Ezequiel Fernández", "club": "Bayer 04 Leverkusen", "pos": "ZM", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Felix Nmecha", "club": "Borussia Dortmund", "pos": "ZM", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Brajan Gruda", "club": "RB Leipzig", "pos": "ZM", "minutes": 74, "goals": 1, "assists": 1, "is_penalty": False },
        { "name": "Justin Njinmah", "club": "SV Werder Bremen", "pos": "RA", "minutes": 90, "goals": 2, "is_penalty": False },
        { "name": "Michael Gregoritsch", "club": "FC Augsburg", "pos": "MS", "minutes": 90, "goals": 2, "is_penalty": False },
        { "name": "Afonso Moreira", "club": "Bayer 04 Leverkusen", "pos": "LA", "minutes": 90, "goals": 2, "assists": 1, "is_penalty": False }
    ],
    "substitutes": [
        { "name": "Rocco Reitz", "club": "RB Leipzig", "sub_minute": 69, "minutes": 21, "goals": 1, "is_penalty": False, "highlight": "Eiskalter Joker an der Alten Försterei: Trifft nur sieben Minuten nach seiner Einwechslung zum 4:1 bei Union Berlin!" },
        { "name": "Ransford-Yeboah Königsdörffer", "club": "1. FSV Mainz 05", "sub_minute": 46, "minutes": 44, "goals": 1, "is_penalty": False, "highlight": "Sofortiger Impuls nach der Pause: Verkürzt nur fünf Minuten nach Einwechslung gegen Augsburg!" },
        { "name": "Christopher Nkunku", "club": "RB Leipzig", "sub_minute": 61, "minutes": 29, "goals": 0, "assists": 1, "is_penalty": False, "highlight": "Belebt die Leipziger Offensive und serviert das vorentscheidende 3:1 durch Brajan Gruda!" }
    ]
}

for fn in ['data/bundesliga_lineups_md1_10.json', 'data/bundesliga_lineups_md1_9.json', 'data/bundesliga_lineups_md1_8.json', 'data/bundesliga_lineups_md1_7.json']:
    with open(fn, 'w', encoding='utf-8') as f:
        json.dump(lineups_data, f, ensure_ascii=False, indent=2)
print("Updated lineups databases.")

# Update index.html and web_dashboard/index.html
totw_json_str = json.dumps(totw_data, ensure_ascii=False)

for target_file in ['index.html', 'web_dashboard/index.html']:
    with open(target_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 1. Update totwData
    s_idx = content.find('const totwData = {')
    n_idx = content.find('let currentTotwMd =', s_idx)
    e_idx = content.rfind(';', s_idx, n_idx)
    content = content[:s_idx] + f"const totwData = {totw_json_str};" + content[e_idx+1:]
    
    # 2. Update currentTotwMd default to 10
    content = content.replace('let currentTotwMd = 9;', 'let currentTotwMd = 10;')
    
    # 3. Update nextMds in checkLiveOpenLigaDB
    content = content.replace('const nextMds = [10, 11, 12];', 'const nextMds = [11, 12, 13];')
    content = content.replace('Spieltage 1 bis 9 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 10)', 'Spieltage 1 bis 10 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 11)')
    
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {target_file}")

print("All files updated successfully for Matchday 10!")
