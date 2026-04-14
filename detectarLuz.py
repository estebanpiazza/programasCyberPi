import cyberpi
import time

while True:
    # 1. Obtenemos el valor del sensor de luz
    luz = cyberpi.get_brightness()
    
    # 2. Imprimimos el valor en la pantalla de la CyberPi
    cyberpi.console.println(str(luz))
    
    # 3. Pausa de medio segundo
    time.sleep(0.5)