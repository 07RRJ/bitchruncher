import os, sys
from win32com.client import Dispatch  # type: ignore[import-untyped]


def create_desktop_shortcut(shortcut_name="BitChruncher.lnk"):
    desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
    shortcut_path = os.path.join(desktop, shortcut_name)

    if os.path.exists(shortcut_path):
        return

    if getattr(sys, 'frozen', False):
        target = sys.executable
    else:
        target = os.path.abspath(sys.argv[0])

    shell = Dispatch("WScript.Shell")
    shortcut = shell.CreateShortCut(shortcut_path)
    shortcut.Targetpath = target
    shortcut.WorkingDirectory = os.path.dirname(target)
    shortcut.IconLocation = target
    shortcut.save()