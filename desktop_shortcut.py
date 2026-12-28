import os, sys
from win32com.client import Dispatch  # type: ignore[import-untyped]


def create_desktop_shortcut(shortcut_name="BitChruncher.lnk"):
    # Get the desktop path for the current user
    desktop = os.path.join(os.environ['USERPROFILE'], 'Desktop')
    shortcut_path = os.path.join(desktop, shortcut_name)

    # Check if shortcut already exists
    if os.path.exists(shortcut_path):
        return

    # Get the path to the current running script or executable
    if getattr(sys, 'frozen', False):
        # If bundled by PyInstaller or similar
        target = sys.executable
    else:
        # Running as a script
        target = os.path.abspath(sys.argv[0])

    # Create the shortcut
    shell = Dispatch("WScript.Shell")
    shortcut = shell.CreateShortCut(shortcut_path)
    shortcut.Targetpath = target
    shortcut.WorkingDirectory = os.path.dirname(target)
    shortcut.IconLocation = target  # Optional: use the executable's icon
    shortcut.save()

# Example usage
