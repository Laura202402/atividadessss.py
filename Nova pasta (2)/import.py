import pyautogui #importando a biblioteca pyautogui

for i in range(10):
#movendo o mouse em um quadrado que se move
    pyautogui.moveTo(100 + 10 * i, 100 + 10 * i, duration=0.25)
    