
import pyautogui as pag
import time
import ctypes


pag.FAILSAFE = False

# Verhindert Standby und Bildschirmabschaltung
ctypes.windll.kernel32.SetThreadExecutionState(0x80000002)  # ES_CONTINUOUS | ES_DISPLAY_REQUIRED

while True:
    pag.moveRel(200, 0, duration=0.5)
    pag.moveRel(-200, 0, duration=0.5)
    pag.click()  # Linksklick an der aktuellen Mausposition
    time.sleep(10) # alle 10 Sekunden Maus bewegen
   