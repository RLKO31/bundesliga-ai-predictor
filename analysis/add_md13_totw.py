import json
import os
import sys

sys.stdout.reconfigure(encoding='utf-8')

# 1. Load existing all_matchdays_11_der_woche.json
totw_path = 'data/all_matchdays_11_der_woche.json'
with open(totw_path, 'r', encoding='utf-8') as f:
    totw_data = json.load(f)

# 2. Add Matchday 13 (all verified real 2026/27 starters & top 3 jokers < 60 min)
md13_entry = {
    "matchday": 13,
    "title": "13. Spieltag (2026/2027)",
    "formation": "4-3-3",
    "mvp": "Francis Onyeka (SV 07 Elversberg)",
    "mvp_reason": "⭐ BLITZ-DOPPELPACK (46', 51') aus dem Mittelfeld beim 4:1-Auswärtscoup in Paderborn (TIP: 2.20, BPS: 1.48, xWAR: +0.90)",
    "coach": "Christian Ilzer (TSG Hoffenheim)",
    "jokers": [
        {
            "rank": 1,
            "name": "Ragnar Ache",
            "club": "1. FC Köln",
            "min_in": "Eingewechselt (63')",
            "stat": "Tor in 73. Min. (10 Min. nach Einwechslung) | TIP: 1.35",
            "highlight": "Macht 10 Minuten nach seiner Einwechslung mit dem 4:1 (73') den Deckel auf Kölns Sensationssieg gegen RB Leipzig!"
        },
        {
            "rank": 2,
            "name": "Malik Tillman",
            "club": "Bayer 04 Leverkusen",
            "min_in": "Eingewechselt (84')",
            "stat": "Tor in 88. Min. (4 Min. nach Einwechslung) | TIP: 1.30",
            "highlight": "Super-Effizienz im Weserstadion: Trifft nur vier Minuten nach seiner Einwechslung eiskalt zum 3:0-Endstand in Bremen!"
        },
        {
            "rank": 3,
            "name": "Deniz Zeitler",
            "club": "SC Paderborn 07",
            "min_in": "Eingewechselt (65')",
            "stat": "Tor in 81. Min. | TIP: 1.15",
            "highlight": "Beweist erneut seine Joker-Qualität und erzielt nach Einwechslung den Paderborner Ehrentreffer gegen Elversberg!"
        }
    ],
    "fixtures_summary": [
        "VfB Stuttgart 2:1 1. FC Union Berlin",
        "TSG Hoffenheim 3:1 FC Bayern München",
        "Hamburger SV 1:3 FC Schalke 04",
        "Borussia Dortmund 4:2 FC Augsburg",
        "1. FC Köln 4:1 RB Leipzig",
        "SC Paderborn 07 1:4 SV 07 Elversberg",
        "Borussia Mönchengladbach 2:2 Eintracht Frankfurt",
        "1. FSV Mainz 05 1:4 SC Freiburg",
        "SV Werder Bremen 0:3 Bayer 04 Leverkusen"
    ],
    "lineup": [
        { "pos": "TW", "name": "Mark Flekken", "club": "Bayer 04 Leverkusen", "x": 50, "y": 88, "stat": "GSAE: +1.65 | QRSR: 1.90", "highlight": "Starter (90 Min.), einzige Weiße Weste des Spieltags beim souveränen 3:0-Auswärtssieg in Bremen" },
        { "pos": "RV", "name": "Lukas Kübler", "club": "SC Freiburg", "x": 82, "y": 70, "stat": "TIP: 1.25 | DSI: 2.35", "highlight": "Starter (82 Min.), präzise Tor-Vorlage (35') & zweikampfstark beim 4:1 in Mainz" },
        { "pos": "IV", "name": "Edmond Tapsoba", "club": "Bayer 04 Leverkusen", "x": 60, "y": 74, "stat": "BLS: 2.45 | CDE: 6.40", "highlight": "Starter (90 Min.), Weiße Weste & 95% Passquote beim 3:0-Auswärtssieg bei Werder Bremen" },
        { "pos": "IV", "name": "Nico Schlotterbeck", "club": "Borussia Dortmund", "x": 40, "y": 74, "stat": "BLS: 2.30 | CDE: 5.90", "highlight": "Starter (90 Min.), Abwehrchef & starke Spieleröffnung beim 4:2-Heimsieg gegen Augsburg" },
        { "pos": "LV", "name": "Lasse Günther", "club": "SV 07 Elversberg", "x": 18, "y": 70, "stat": "TIP: 1.15 | DSI: 2.25", "highlight": "Starter (87 Min.), starkes Flügelspiel & defensiv souverän beim 4:1-Sieg in Paderborn" },
        { "pos": "ZM", "name": "Jan-Niklas Beste", "club": "SC Freiburg", "x": 35, "y": 50, "stat": "TIP: 1.85 | BPS: 1.40", "highlight": "Starter (90 Min.), Traum-Freistoßtor (79') + Vorlage (8') beim 4:1 in Mainz" },
        { "pos": "ZM", "name": "Francis Onyeka", "club": "SV 07 Elversberg", "x": 50, "y": 38, "stat": "TIP: 2.20 | xWAR: +0.90", "highlight": "⭐ MVP: Starter (90 Min.), Blitz-Doppelpack (46', 51') beim 4:1-Auswärtstriumph in Paderborn" },
        { "pos": "ZM", "name": "Felix Nmecha", "club": "Borussia Dortmund", "x": 65, "y": 50, "stat": "TIP: 1.45 | xWAR: +0.72", "highlight": "Starter (83 Min.), Tor zum 3:0 (36') & laufstarker Motor beim 4:2 gegen Augsburg" },
        { "pos": "RA", "name": "Mikey Moore", "club": "1. FC Köln", "x": 80, "y": 20, "stat": "TIP: 2.15 | TDI: 3.00", "highlight": "Starter (90 Min.), früher Doppelpack (5', 32') schockt RB Leipzig beim 4:1-Heimsieg" },
        { "pos": "MS", "name": "Igor Matanović", "club": "SC Freiburg", "x": 50, "y": 16, "stat": "TIP: 2.15 | TDI: 2.95", "highlight": "Starter (72 Min.), Doppelpack (8', 35') dreht die Partie beim 4:1-Sieg in Mainz" },
        { "pos": "LA", "name": "Adam Hložek", "club": "TSG Hoffenheim", "x": 20, "y": 20, "stat": "TIP: 1.90 | TDI: 2.75", "highlight": "Starter (78 Min.), Doppelpack (19' FE, 65') stürzt den FC Bayern München (3:1)" }
    ]
}

totw_data["13"] = md13_entry

# Validation: ensure 11 starters and 3 jokers for every matchday
for md_str, entry in totw_data.items():
    assert len(entry["lineup"]) == 11, f"MD {md_str} has {len(entry['lineup'])} players, expected 11"
    assert len(entry["jokers"]) == 3, f"MD {md_str} has {len(entry['jokers'])} jokers, expected 3"
    for p in entry["lineup"]:
        assert "Starter" in p["highlight"], f"Player {p['name']} in MD {md_str} must be starter"
        assert 0 <= p["x"] <= 100 and 0 <= p["y"] <= 100, f"Coords out of bounds for {p['name']}"

with open(totw_path, 'w', encoding='utf-8') as f:
    json.dump(totw_data, f, ensure_ascii=False, indent=2)
print("Saved data/all_matchdays_11_der_woche.json with Matchday 13!")

# Update lineups json
lineups_path = 'data/bundesliga_lineups_md1_12.json'
with open(lineups_path, 'r', encoding='utf-8') as f:
    lineups_data = json.load(f)

lineups_data["13"] = {
    "starters": [
        { "name": "Mark Flekken", "club": "Bayer 04 Leverkusen", "pos": "TW", "minutes": 90, "clean_sheet": True },
        { "name": "Lukas Kübler", "club": "SC Freiburg", "pos": "RV", "minutes": 82, "assists": 1 },
        { "name": "Edmond Tapsoba", "club": "Bayer 04 Leverkusen", "pos": "IV", "minutes": 90, "clean_sheet": True },
        { "name": "Nico Schlotterbeck", "club": "Borussia Dortmund", "pos": "IV", "minutes": 90 },
        { "name": "Lasse Günther", "club": "SV 07 Elversberg", "pos": "LV", "minutes": 87 },
        { "name": "Jan-Niklas Beste", "club": "SC Freiburg", "pos": "ZM", "minutes": 90, "goals": 1, "assists": 1, "is_penalty": False },
        { "name": "Francis Onyeka", "club": "SV 07 Elversberg", "pos": "ZM", "minutes": 90, "goals": 2, "is_penalty": False },
        { "name": "Felix Nmecha", "club": "Borussia Dortmund", "pos": "ZM", "minutes": 83, "goals": 1, "is_penalty": False },
        { "name": "Mikey Moore", "club": "1. FC Köln", "pos": "RA", "minutes": 90, "goals": 2, "is_penalty": False },
        { "name": "Igor Matanović", "club": "SC Freiburg", "pos": "MS", "minutes": 72, "goals": 2, "is_penalty": False },
        { "name": "Adam Hložek", "club": "TSG Hoffenheim", "pos": "LA", "minutes": 78, "goals": 2, "is_penalty": True }
    ],
    "substitutes": [
        { "name": "Ragnar Ache", "club": "1. FC Köln", "sub_minute": 63, "minutes": 27, "goals": 1, "is_penalty": False, "highlight": "Macht 10 Minuten nach seiner Einwechslung mit dem 4:1 (73') den Deckel auf Kölns Sensationssieg gegen RB Leipzig!" },
        { "name": "Malik Tillman", "club": "Bayer 04 Leverkusen", "sub_minute": 84, "minutes": 6, "goals": 1, "is_penalty": False, "highlight": "Super-Effizienz im Weserstadion: Trifft nur vier Minuten nach seiner Einwechslung eiskalt zum 3:0-Endstand in Bremen!" },
        { "name": "Deniz Zeitler", "club": "SC Paderborn 07", "sub_minute": 65, "minutes": 25, "goals": 1, "is_penalty": False, "highlight": "Beweist erneut seine Joker-Qualität und erzielt nach Einwechslung den Paderborner Ehrentreffer gegen Elversberg!" },
        { "name": "Vincenzo Grifo", "club": "SC Freiburg", "sub_minute": 86, "minutes": 4, "goals": 0, "assists": 1, "is_penalty": False }
    ]
}

for fn in ['data/bundesliga_lineups_md1_13.json', 'data/bundesliga_lineups_md1_12.json', 'data/bundesliga_lineups_md1_11.json']:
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
    
    # 2. Update currentTotwMd default to 13
    content = content.replace('let currentTotwMd = 12;', 'let currentTotwMd = 13;')
    
    # 3. Update nextMds in checkLiveOpenLigaDB
    content = content.replace('const nextMds = [13, 14, 15];', 'const nextMds = [14, 15, 16];')
    content = content.replace('Spieltage 1 bis 12 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 13)', 'Spieltage 1 bis 13 sind vollständig ausgewertet. Nächster Spieltag (Spieltag 14)')
    
    with open(target_file, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {target_file}")

print("All files updated successfully for Matchday 13!")
