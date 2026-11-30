import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Load existing all_matchdays_11_der_woche.json
totw_path = 'data/all_matchdays_11_der_woche.json'
with open(totw_path, 'r', encoding='utf-8') as f:
    totw_data = json.load(f)

# 2. Add Matchday 11 (all verified real 2026/27 starters & top 3 jokers < 60 min)
md11_entry = {
    "matchday": 11,
    "title": "11. Spieltag (2026/2027)",
    "formation": "4-3-3",
    "mvp": "Stefano Marino (SC Paderborn 07)",
    "mvp_reason": "⭐ HATTRICK (39', 45'+4', 57') in nur 59 Einsatzminuten beim historischen 8:1-Kantersieg gegen den FC Schalke 04 (TIP: 3.00, xWAR: +1.10)",
    "coach": "Ralf Kettemann (SC Paderborn 07)",
    "jokers": [
        {
            "rank": 1,
            "name": "Phillip Tietz",
            "club": "1. FSV Mainz 05",
            "min_in": "Eingewechselt (66')",
            "stat": "Ausgleichstor in 85. Min. | TIP: 1.35",
            "highlight": "Leitet mit dem späten 1:1 (85.) die furiose Mainzer Aufholjagd zum 2:1-Heimsieg gegen Union Berlin ein!"
        },
        {
            "rank": 2,
            "name": "Christoph Baumgartner",
            "club": "RB Leipzig",
            "min_in": "Eingewechselt (66')",
            "stat": "Tor in 93. Min. (Drop-Kick) | TIP: 1.30",
            "highlight": "Spektakulärer Last-Minute-Joker: Rettet RB Leipzig mit einem Drop-Kick in der 93. Minute das 2:2 in Freiburg!"
        },
        {
            "rank": 3,
            "name": "Felix Götze",
            "club": "SC Paderborn 07",
            "min_in": "Eingewechselt (76')",
            "stat": "Tor in 96. Min. (14 Min. Einsatzzeit) | TIP: 1.25",
            "highlight": "Setzt in der 96. Minute nach nur 14 Minuten auf dem Platz den historischen 8:1-Schlusspunkt gegen Ex-Klub Schalke 04!"
        }
    ],
    "fixtures_summary": [
        "SV Werder Bremen 3:3 Borussia Mönchengladbach",
        "1. FSV Mainz 05 2:1 1. FC Union Berlin",
        "Hamburger SV 0:0 FC Bayern München",
        "1. FC Köln 5:0 SV 07 Elversberg",
        "SC Paderborn 07 8:1 FC Schalke 04",
        "VfB Stuttgart 2:2 Eintracht Frankfurt",
        "SC Freiburg 2:2 RB Leipzig",
        "TSG Hoffenheim 0:4 FC Augsburg",
        "Borussia Dortmund 1:2 Bayer 04 Leverkusen"
    ],
    "lineup": [
        { "pos": "TW", "name": "Daniel Heuer Fernandes", "club": "Hamburger SV", "x": 50, "y": 88, "stat": "GSAE: +1.65 | QRSR: 1.90", "highlight": "Starter (90 Min.), Weiße Weste & überragende Paraden beim 0:0 gegen FC Bayern München" },
        { "pos": "RV", "name": "Jano ter Horst", "club": "SC Paderborn 07", "x": 82, "y": 70, "stat": "TIP: 1.40 | DSI: 2.30", "highlight": "Starter (90 Min.), Führungstor (21') & Offensivdrang beim 8:1 gegen FC Schalke 04" },
        { "pos": "IV", "name": "Abdulai Juma Bah", "club": "FC Augsburg", "x": 60, "y": 74, "stat": "BLS: 2.50 | CDE: 6.40", "highlight": "Starter (90 Min.), Tor zum 4:0 (45') & Weiße Weste beim Auswärtssieg in Hoffenheim" },
        { "pos": "IV", "name": "Joël Schmied", "club": "1. FC Köln", "x": 40, "y": 74, "stat": "BLS: 2.35 | CDE: 6.10", "highlight": "Starter (90 Min.), Weiße Weste & makellose Zweikampfbilanz beim 5:0 gegen Elversberg" },
        { "pos": "LV", "name": "Anthony Caci", "club": "1. FSV Mainz 05", "x": 18, "y": 70, "stat": "TIP: 1.45 | DSI: 2.40", "highlight": "Starter (90 Min.), Siegtor in der 92. Minute dreht die Partie gegen Union Berlin (2:1)" },
        { "pos": "ZM", "name": "Yannik Keitel", "club": "FC Augsburg", "x": 35, "y": 50, "stat": "BPS: 1.40 | TIP: 1.35", "highlight": "Starter (90 Min.), Dosenöffner-Tor (12') & dominante Zentrumskontrolle beim 4:0 in Hoffenheim" },
        { "pos": "ZM", "name": "Ezequiel Fernández", "club": "Bayer 04 Leverkusen", "x": 50, "y": 38, "stat": "TIP: 1.42 | BPS: 1.45", "highlight": "Starter (90 Min.), Siegtor zum 2:1 (80') entscheidet das Topspiel bei Borussia Dortmund" },
        { "pos": "ZM", "name": "Fabian Rieder", "club": "FC Augsburg", "x": 65, "y": 50, "stat": "TIP: 1.45 | BPS: 1.38", "highlight": "Starter (90 Min.), Tor zum 2:0 (23') & taktgeberischer Dreh- und Angelpunkt in Hoffenheim" },
        { "pos": "RA", "name": "Saïd El Mala", "club": "1. FC Köln", "x": 80, "y": 20, "stat": "TIP: 2.15 | TDI: 3.05", "highlight": "Starter (90 Min.), Doppelpack (16', 68') beim 5:0-Heimfeuerwerk gegen SV 07 Elversberg" },
        { "pos": "MS", "name": "Stefano Marino", "club": "SC Paderborn 07", "x": 50, "y": 16, "stat": "TIP: 3.00 | xWAR: +1.10", "highlight": "⭐ MVP: Starter (59 Min.), lupenreiner Hattrick (39', 45'+4', 57') beim 8:1 gegen Schalke" },
        { "pos": "LA", "name": "Marius Bülter", "club": "1. FC Köln", "x": 20, "y": 20, "stat": "TIP: 2.95 | TDI: 3.60", "highlight": "Starter (90 Min.), Hattrick (8', 39', 63') beim 5:0-Triumph über SV 07 Elversberg" }
    ]
}

totw_data["11"] = md11_entry

# Validation: ensure 11 starters and 3 jokers for every matchday
for md_str, entry in totw_data.items():
    assert len(entry["lineup"]) == 11, f"MD {md_str} has {len(entry['lineup'])} players, expected 11"
    assert len(entry["jokers"]) == 3, f"MD {md_str} has {len(entry['jokers'])} jokers, expected 3"
    for p in entry["lineup"]:
        assert "Starter" in p["highlight"], f"Player {p['name']} in MD {md_str} must be starter"
        assert 0 <= p["x"] <= 100 and 0 <= p["y"] <= 100, f"Coords out of bounds for {p['name']}"

with open(totw_path, 'w', encoding='utf-8') as f:
    json.dump(totw_data, f, ensure_ascii=False, indent=2)
print("Saved data/all_matchdays_11_der_woche.json with Matchday 11!")

# Update lineups json
lineups_path = 'data/bundesliga_lineups_md1_10.json'
with open(lineups_path, 'r', encoding='utf-8') as f:
    lineups_data = json.load(f)

lineups_data["11"] = {
    "starters": [
        { "name": "Daniel Heuer Fernandes", "club": "Hamburger SV", "pos": "TW", "minutes": 90, "clean_sheet": True },
        { "name": "Jano ter Horst", "club": "SC Paderborn 07", "pos": "RV", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Abdulai Juma Bah", "club": "FC Augsburg", "pos": "IV", "minutes": 90, "clean_sheet": True, "goals": 1, "is_penalty": False },
        { "name": "Joël Schmied", "club": "1. FC Köln", "pos": "IV", "minutes": 90, "clean_sheet": True },
        { "name": "Anthony Caci", "club": "1. FSV Mainz 05", "pos": "LV", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Yannik Keitel", "club": "FC Augsburg", "pos": "ZM", "minutes": 90, "clean_sheet": True, "goals": 1, "is_penalty": False },
        { "name": "Ezequiel Fernández", "club": "Bayer 04 Leverkusen", "pos": "ZM", "minutes": 90, "goals": 1, "is_penalty": False },
        { "name": "Fabian Rieder", "club": "FC Augsburg", "pos": "ZM", "minutes": 90, "clean_sheet": True, "goals": 1, "is_penalty": False },
        { "name": "Saïd El Mala", "club": "1. FC Köln", "pos": "RA", "minutes": 90, "goals": 2, "is_penalty": False },
        { "name": "Stefano Marino", "club": "SC Paderborn 07", "pos": "MS", "minutes": 59, "goals": 3, "is_penalty": False },
        { "name": "Marius Bülter", "club": "1. FC Köln", "pos": "LA", "minutes": 90, "goals": 3, "is_penalty": False }
    ],
    "substitutes": [
        { "name": "Phillip Tietz", "club": "1. FSV Mainz 05", "sub_minute": 66, "minutes": 24, "goals": 1, "is_penalty": False, "highlight": "Leitet mit dem späten 1:1 (85.) die furiose Mainzer Aufholjagd zum 2:1-Heimsieg gegen Union Berlin ein!" },
        { "name": "Christoph Baumgartner", "club": "RB Leipzig", "sub_minute": 66, "minutes": 24, "goals": 1, "is_penalty": False, "highlight": "Spektakulärer Last-Minute-Joker: Rettet RB Leipzig mit einem Drop-Kick in der 93. Minute das 2:2 in Freiburg!" },
        { "name": "Felix Götze", "club": "SC Paderborn 07", "sub_minute": 76, "minutes": 14, "goals": 1, "is_penalty": False, "highlight": "Setzt in der 96. Minute nach nur 14 Minuten auf dem Platz den historischen 8:1-Schlusspunkt gegen Ex-Klub Schalke 04!" },
        { "name": "Deniz Zeitler", "club": "SC Paderborn 07", "sub_minute": 59, "minutes": 31, "goals": 1, "is_penalty": False },
        { "name": "Gabriel Vidović", "club": "SC Paderborn 07", "sub_minute": 59, "minutes": 31, "goals": 1, "is_penalty": True }
    ]
}

for fn in ['data/bundesliga_lineups_md1_11.json', 'data/bundesliga_lineups_md1_10.json', 'data/bundesliga_lineups_md1_9.json']:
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
    
    # 2. Update currentTotwMd default to 11
    content = content.replace('let currentTotwMd = 10;', 'let currentTotwMd = 11;')
    
    # 3. Update nextMds in checkLiveOpenLigaDB
    content = content.replace('const nextMds = [11, 12, 13];', 'const nextMds = [12, 13, 14];')
    content = content.replace('Spieltage 1 bis 10 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 11)', 'Spieltage 1 bis 11 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 12)')
    
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {target_file}")

print("All files updated successfully for Matchday 11!")
