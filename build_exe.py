"""
Baut GBR_SL3.exe (einzelne Datei mit Icon).

Start:  py build_exe.py     (oder build_exe.bat doppelklicken)
Ergebnis: ..\gbr_sl3_exe\GBR_SL3.exe

Voraussetzung: pip install pyinstaller
Die Seiten werden aus pages/__init__.py (PAGE_MODULES) gelesen, neue Seiten müssen dort eingetragen sein.
"""
import ast
import os
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(os.path.dirname(ROOT), "gbr_sl3_exe")
WORK_DIR = os.path.join(OUT_DIR, "_build_work")
ICON = os.path.join(ROOT, "app_icon.ico")
APP_NAME = "GBR_SL3"


def read_page_modules() -> list:
    """Liest die Liste PAGE_MODULES aus pages/__init__.py, ohne das Paket zu importieren."""
    path = os.path.join(ROOT, "pages", "__init__.py")
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", None) == "PAGE_MODULES" for t in node.targets):
            return [elt.value for elt in node.value.elts]
    raise SystemExit("PAGE_MODULES nicht in pages/__init__.py gefunden")


def main() -> int:
    try:
        import PyInstaller  # noqa: F401
    except ImportError:
        print("PyInstaller fehlt. Installieren mit:  py -m pip install pyinstaller")
        return 1
    if not os.path.exists(ICON):
        print(f"Icon fehlt: {ICON}")
        return 1

    pages = read_page_modules()
    hidden = []
    for name in pages:
        hidden += ["--hidden-import", f"pages.page_data.{name}"]
    print(f"{len(pages)} Seiten werden eingebunden.")

    # alte Zwischenstände entfernen, damit nichts veraltet
    if os.path.isdir(WORK_DIR):
        shutil.rmtree(WORK_DIR)
    os.makedirs(WORK_DIR, exist_ok=True)

    cmd = [
        sys.executable, "-m", "PyInstaller",
        "--noconfirm", "--clean", "--onefile", "--console",
        "--name", APP_NAME,
        "--icon", ICON,
        "--hidden-import", "pages.page_data",
        *hidden,
        "--collect-submodules", "utils",
        "--collect-submodules", "gamedata",
        "--collect-submodules", "Prompt",
        "--distpath", OUT_DIR,
        "--workpath", WORK_DIR,
        "--specpath", WORK_DIR,
        "main.py",
    ]
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        print("Build fehlgeschlagen.")
        return result.returncode

    shutil.rmtree(WORK_DIR, ignore_errors=True)
    exe = os.path.join(OUT_DIR, APP_NAME + ".exe")
    print(f"Fertig: {exe}")
    print("Hinweis: save_data.yml und item_statistics.jsonl liegen im Ordner der EXE.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
