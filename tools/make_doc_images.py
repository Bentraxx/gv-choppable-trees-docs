"""Erzeugt die Web-Fassungen der Doku-Bilder (docs/assets/images/) aus den Originalen in <Projekt>/Images.

Originale bleiben unveraendert. UI-Screenshots -> PNG (scharfe Schrift), Fotos -> JPG.
Aufruf:  .venv\\Scripts\\python tools\\make_doc_images.py   (aus Docs/Website)
"""
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
SRC = ROOT / "Images"
OUT = Path(__file__).resolve().parents[1] / "docs" / "assets" / "images"

MAX_W = 1600          # breiter wird nichts (Inhaltsspalte der Seite ist schmaler)
PHOTO_W = 1920

# Zielname: (Quelldatei, Zuschnitt (l, o, r, u) in Originalpixeln oder None, Art)
IMAGES = {
    "plugins-window.png":     ("GV_Choppable_Trees_plugin.png", None, "ui"),
    "nanite-foliage.png":     ("Nanite_Foliage.png", None, "ui"),
    "show-plugin-content.png": ("plugin_content_browser.png", None, "ui"),
    "hero.jpg":             ("chop_main_a2.png", None, "photo"),
    "demo-map-hud.jpg":       ("Chop_Plugin_main_image.png", None, "photo"),
    "menu.png":               ("01_Menue_GVChoppableTrees_Rechtsklick_Ordner.png", (0, 610, 1300, 1400), "ui"),
    "progress.png":           ("10_Fortschritt_BuildingMesh.png", None, "ui"),
    "report-check.png":       ("20_Report_Check_BalticPine.png", None, "ui"),
    "report-make-choppable.png": ("11_Report_MakeChoppable_NorwaySpruce.png", None, "ui"),
    "report-register.png":    ("07_Report_RegisterPackData_EnglishOak.png", None, "ui"),
    "rebuilt-trees.png":      ("12_ProjectData_Megaplant_Chop_NorwaySpruce.png", (0, 940, 1300, 1400), "ui"),
    "projectdata.png":        ("08_ContentBrowser_GVChoppableTrees_ProjectData.png", (0, 940, 1300, 1400), "ui"),
    "low-branches.jpg":       ("25_Negativbeispiel_EnglishOak_0033_tiefe_Aeste_abgeschnitten.png", None, "photo"),
    "chop-tree-set.png":      ("23_ChopTreeSet_EnglishOak_Trees_aufgeklappt.png", (0, 160, 1700, 830), "ui"),
    "gamemode-override.png":  ("29_WorldSettings_GameModeOverride_GM_ChopDemo.png", None, "ui"),
    "character-components.png": ("22_BP_ChopCharacter_Komponenten.png", None, "ui"),
    "manager-in-level.png":   ("17_DemoMap_ChopTreeManager_Details.png", None, "ui"),
    "trunk-collider.jpg":     ("24_Kollision_PlayerCollision_EnglishOak_0067.png", (480, 370, 1880, 1400), "photo"),
    "pcg-graphs.png":         ("18_PCG_PineEU_TrunkCollision_Choppable.png", None, "ui"),
    "pcg-graph.png":          ("21_PCG_Graph_TrunkCollision_offen.png", None, "ui"),
    "stumps.png":             ("15_Pack_Stumps_EnglishOak.png", (0, 960, 2040, 1400), "ui"),
    "settings-manager.png":   ("28_ChopTreeManager_Details_komplett.png", None, "ui"),
    "settings-chop-tool.png": ("26_BP_ChopCharacter_AC_ChopTool_Details.png", None, "ui"),
    "tree-profiles.png":      ("27_DT_ChopTreeProfiles.png", (0, 90, 1690, 860), "ui"),
    "plugin-blueprints.png":  ("19_Plugin_Blueprints.png", None, "ui"),
}


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, (src, box, kind) in IMAGES.items():
        im = Image.open(SRC / src)
        if box:
            im = im.crop(box)
        limit = PHOTO_W if kind == "photo" else MAX_W
        if im.width > limit:
            im = im.resize((limit, round(im.height * limit / im.width)), Image.LANCZOS)
        if kind == "photo":
            im.convert("RGB").save(OUT / name, quality=86, optimize=True, progressive=True)
        else:
            im.convert("RGB").save(OUT / name, optimize=True)
        print("%-28s %4dx%-4d %6.0f KB  <- %s" % (name, im.width, im.height, (OUT / name).stat().st_size / 1024, src))


if __name__ == "__main__":
    main()
