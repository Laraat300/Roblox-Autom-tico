import pyautogui
import time

pyautogui.PAUSE = 0.5

pyautogui.alert("para iniciar a automação clique em ok")
time.sleep(3)

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.write("https://www.roblox.com/pt/Login")
pyautogui.press("enter")
time.sleep(3)

pyautogui.click(x=868, y=346)

usuario = "exemplo"
senha = "exeplo de senha"

pyautogui.write(usuario)
pyautogui.press("tab")
pyautogui.write(senha)
pyautogui.press("tab")
pyautogui.press("enter")