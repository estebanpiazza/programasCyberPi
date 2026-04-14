sonido:

import cyberpi
import time

while True:
    # 1. Obtenemos el valor del sensor de sonido
    sonido = cyberpi.get_loudness()
    
    # 2. Imprimimos el valor en la pantalla
    cyberpi.console.println(str(sonido))
    
    # 3. Pausa de medio segundo
    time.sleep(0.5)