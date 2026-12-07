import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Load existing all_matchdays_11_der_woche.json
totw_path = 'data/all_matchdays_11_der_woche.json'
with open(totw_path, 'r', encoding='utf-8') as f:
    totw_data = json.load(f)

# 2. Add Matchday 12 (all verified real 2026/27 starters & top 3 jokers < 60 min)
md12_entry = {
    "matchday": 12,
    "title": "12. Spieltag (2026/2027)",
    "formation": "4-3-3",
    "mvp": "Noel Futkeu (SV 07 Elversberg)",
    "mvp_reason": "⭐ GEBURTSTAGS-DOPPELPACK (19', 41') führt Elversberg zum sensationellen 5:2-Heimsieg gegen den VfB Stuttgart (TIP: 2.25, TDI: 3.15, xWAR: +0.92)",
    "coach": "Vincent Wagner (SV 07 Elversberg)",
    "jokers": [
        {
            "rank": 1,
            "name": "Patrik Schick",
            "club": "Bayer 04 Leverkusen",
            "min_in": "Eingewechselt (56')",
            "stat": "Lupenreiner Hattrick (80', 89', 96' FE) | TIP: 2.70",
            "highlight": "Jahrhundert-Joker: Dreht nach seiner Einwechslung in der 56. Minute mit einem Hattrick ein 0:1 im Alleingang zum 3:1 gegen Gladbach!"
        },
        {
            "rank": 2,
            "name": "Nicolás Capaldo",
            "club": "Hamburger SV",
            "min_in": "Eingewechselt (79')",
            "stat": "Siegtor in 92. Min. (11 Min. Einsatzzeit) | TIP: 1.35",
            "highlight": "Eiskalter Last-Minute-Joker: Erzielt in der 92. Minute den umjubelten 2:1-Auswärtssieg für den HSV an der Alten Försterei!"
        },
        {
            "rank": 3,
            "name": "Lee Jae-sung",
            "club": "1. FSV Mainz 05",
            "min_in": "Eingewechselt (65')",
            "stat": "Siegtor in 82. Min. | TIP: 1.30",
            "highlight": "Entscheidet nach Einwechslung mit dem 2:1-Führungstreffer in der 82. Minute den 3:1-Auswärtscoup bei RB Leipzig!"
        }
    ],
    "fixtures_summary": [
        "Bayer 04 Leverkusen 3:1 Borussia Mönchengladbach",
        "Eintracht Frankfurt 2:1 SV Werder Bremen",
        "SV 07 Elversberg 5:2 VfB Stuttgart",
        "FC Augsburg 2:0 1. FC Köln",
        "FC Schalke 04 0:1 Borussia Dortmund",
        "FC Bayern München 1:0 SC Paderborn 07",
        "RB Leipzig 1:3 1. FSV Mainz 05",
        "SC Freiburg 1:1 TSG Hoffenheim",
        "1. FC Union Berlin 1:2 Hamburger SV"
    ],
    "lineup": [
        { "pos": "TW", "name": "Sven Ulreich", "club": "FC Bayern München", "x": 50, "y": 88, "stat": "GSAE: +1.60 | QRSR: 1.85", "highlight": "Starter (90 Min.), vertritt Urbig glänzend mit Weißer Weste & starken Paraden beim 1:0 gegen Paderborn" },
        { "pos": "RV", "name": "Stefan Posch", "club": "1. FSV Mainz 05", "x": 82, "y": 70, "stat": "BLS: 2.40 | DSI: 2.55", "highlight": "Starter (90 Min.), Vorlage zum 1:0 (3') & überragende Abwehrarbeit beim 3:1-Coup in Leipzig" },
        { "pos": "IV", "name": "Jonathan Tah", "club": "FC Bayern München", "x": 60, "y": 74, "stat": "BLS: 2.38 | CDE: 6.20", "highlight": "Starter (90 Min.), Weiße Weste & 95% Passquote beim 1:0-Arbeitssieg gegen SC Paderborn" },
        { "pos": "IV", "name": "Abdulai Juma Bah", "club": "FC Augsburg", "x": 40, "y": 74, "stat": "BLS: 2.45 | CDE: 6.30", "highlight": "Starter (90 Min.), Weiße Weste & Lufthoheit beim 2:0-Heimsieg gegen den 1. FC Köln" },
        { "pos": "LV", "name": "Lasse Günther", "club": "SV 07 Elversberg", "x": 18, "y": 70, "stat": "TIP: 1.45 | DSI: 2.35", "highlight": "Starter (90 Min.), Schlusspunkt zum 5:2 (79') & unermüdlicher Antreiber auf links gegen Stuttgart" },
        { "pos": "ZM", "name": "Francis Onyeka", "club": "SV 07 Elversberg", "x": 35, "y": 50, "stat": "TIP: 1.45 | BPS: 1.38", "highlight": "Starter (90 Min.), Dosenöffner-Tor zum 1:0 (13') beim 5:2-Spektakel gegen den VfB Stuttgart" },
        { "pos": "ZM", "name": "Farès Chaïbi", "club": "Eintracht Frankfurt", "x": 50, "y": 38, "stat": "TIP: 1.40 | BPS: 1.32", "highlight": "Starter (90 Min.), Siegtor zum 2:1 (64') dreht das Spiel gegen SV Werder Bremen" },
        { "pos": "ZM", "name": "Fábio Vieira", "club": "Hamburger SV", "x": 65, "y": 50, "stat": "TIP: 1.25 | BPS: 1.35", "highlight": "Starter (90 Min.), eiskaltes Elfmetertor (17') & Spielmacher beim 2:1-Sieg bei Union Berlin" },
        { "pos": "RA", "name": "Michael Olise", "club": "FC Bayern München", "x": 80, "y": 20, "stat": "TIP: 1.50 | TDI: 2.45", "highlight": "Starter (85 Min.), goldenes 1:0-Siegtor (11') sichert Bayern drei Punkte gegen Paderborn" },
        { "pos": "MS", "name": "Noel Futkeu", "club": "SV 07 Elversberg", "x": 50, "y": 16, "stat": "TIP: 2.25 | xWAR: +0.92", "highlight": "⭐ MVP: Starter (90 Min.), Doppelpack (19', 41') an seinem 24. Geburtstag beim 5:2 gegen Stuttgart" },
        { "pos": "LA", "name": "Maurice Krattenmacher", "club": "SV 07 Elversberg", "x": 20, "y": 20, "stat": "TIP: 1.45 | TDI: 2.30", "highlight": "Starter (90 Min.), Tor zum 4:0 (72') & wirbelnde Dribblings beim 5:2 gegen den VfB Stuttgart" }
    ]
}

totw_data["12"] = md12_entry

# Validation: ensure 11 starters and 3 jokers for every matchday
for md_str, entry in totw_data.items():
    assert len(entry["lineup"]) == 11, f"MD {md_str} has {len(entry['lineup'])} players, expected 11"
    assert len(entry["jokers"]) == 3, f"MD {md_str} has {len(entry['jokers'])} jokers, expected 3"
    for p in entry["lineup"]:
        assert "Starter" in p["highlight"], f"Player {p['name']} in MD {md_str} must be starter"
        assert 0 <= p["x"] <= 100 and 0 <= p["y"] <= 100, f"Coords out of bounds for {p['name']}"

with open(totw_path, 'w', encoding='utf-8') as f:
    json.dump(totw_data, f, ensure_ascii=False, indent=2)
print("Saved data/all_matchdays_11_der_woche.json with Matchday 12!")

# Update lineups json
lineups_path = 'data/bundesliga_lineups_md1_11.json'
with open(lineups_path, 'r', encoding='utf-8') as f:
    lineups_data = json.load(f)

lineups_data["12"] = {
    "starters": [
        { "name": "Sven Ulreich", "club": "FC Bayern München", "pos": "TW", "minutes": 90, "clean_sheet": True },
        { "name": "Stefan Posch", "club": "1. FSV Mainz 05", "pos": "RV", "minutes": 90, "assists": 1 },
        { "name": "Jonathan Tah", "club": "FC Bayern München", "pos": "IV", "minutes": 90, "clean_sheet": True },
        { "name": "Abdulai Juma Bah", "club": "FC Augsburg", "pos": "IV", "minutes": 90, "clean_sheet": True },
        { "name": "Lasse Günther", "club": "SV 07 Elversberg", "pos": "LV", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Francis Onyeka", "club": "SV 07 Elversberg", "pos": "ZM", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Farès Chaïbi", "club": "Eintracht Frankfurt", "pos": "ZM", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Fábio Vieira", "club": "Hamburger SV", "pos": "ZM", "minutes": 90, "goals": 1, "is_penalty": True },
        { "name": "Michael Olise", "club": "FC Bayern München", "pos": "RA", "minutes": 85, "goals": 1, "is_penalty": False },
        { "name": "Noel Futkeu", "club": "SV 07 Elversberg", "pos": "MS", "minutes": 90, "goals": 2, "is_penalty": False },
        { "name": "Maurice Krattenmacher", "club": "SV 07 Elversberg", "pos": "LA", "minutes": 90, "goals": 1, "is_penalty": False }
    ],
    "substitutes": [
        { "name": "Patrik Schick", "club": "Bayer 04 Leverkusen", "sub_minute": 56, "minutes": 34, "goals": 3, "is_penalty": True, "highlight": "Jahrhundert-Joker: Dreht nach seiner Einwechslung in der 56. Minute mit einem Hattrick ein 0:1 im Alleingang zum 3:1 gegen Gladbach!" },
        { "name": "Nicolás Capaldo", "club": "Hamburger SV", "sub_minute": 79, "minutes": 11, "goals": 1, "is_penalty": False, "highlight": "Eiskalter Last-Minute-Joker: Erzielt in der 92. Minute den umjubelten 2:1-Auswärtssieg für den HSV an der Alten Försterei!" },
        { "name": "Lee Jae-sung", "club": "1. FSV Mainz 05", "sub_minute": 65, "minutes": 25, "goals": 1, "is_penalty": False, "highlight": "Entscheidet nach Einwechslung mit dem 2:1-Führungstreffer in der 82. Minute den 3:1-Auswärtscoup bei RB Leipzig!" },
        { "name": "Deniz Undav", "club": "VfB Stuttgart", "sub_minute": 56, "minutes": 34, "goals": 1, "is_penalty": False },
        { "name": "Dženan Pejčinović", "club": "VfB Stuttgart", "sub_minute": 68, "minutes": 22, "goals": 1, "is_penalty": False }
    ]
}

for fn in ['data/bundesliga_lineups_md1_12.json', 'data/bundesliga_lineups_md1_11.json', 'data/bundesliga_lineups_md1_10.json']:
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
    
    # 2. Update currentTotwMd default to 12
    content = content.replace('let currentTotwMd = 11;', 'let currentTotwMd = 12;')
    
    # 3. Update nextMds in checkLiveOpenLigaDB
    content = content.replace('const nextMds = [12, 13, 14];', 'const nextMds = [13, 14, 15];')
    content = content.replace('Spieltage 1 bis 11 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 12)', 'Spieltage 1 bis 12 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 13)')
    
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {target_file}")

print("All files updated successfully for Matchday 12!")
