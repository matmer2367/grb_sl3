import os
import sys

def app_dir() -> str:
    '''
    Folder where save_data.yml and item_statistics.jsonl live, independent of the folder the game is started from.
    - EXE (PyInstaller): the folder of GBR_SL3.exe
    - python main.py: the project folder
    '''
    if getattr(sys, "frozen", False):
        return os.path.dirname(os.path.abspath(sys.executable))
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
