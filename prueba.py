import cyberpi
import time

# La librería buscará automáticamente la placa conectada por USB
cyberpi.console.println("¡Hola desde VSC!")
cyberpi.led.on(255, 255, 0) # Enciende las luces en verde
time.sleep(2)
cyberpi.led.off()