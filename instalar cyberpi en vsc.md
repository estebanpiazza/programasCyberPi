Opción 1: "Modo en Vivo" (El más fácil)
En este modo, el código de Python se ejecuta en tu computadora y le envía las instrucciones a la CyberPi a través del cable USB en tiempo real.

¿Cómo configurarlo?

Abre Visual Studio Code y asegúrate de tener instalada la extensión oficial de Python.

Abre la terminal de VSC (puedes hacerlo con Ctrl + `) e instala la librería oficial de la CyberPi escribiendo esto:

Bash
pip install cyberpi
Conecta tu CyberPi a la computadora por USB.

Crea un archivo llamado prueba.py y escribe tu código:

Python
import cyberpi
import time

# La librería buscará automáticamente la placa conectada por USB
cyberpi.console.println("¡Hola desde VSC!")
cyberpi.led.on(0, 255, 0) # Enciende las luces en verde
time.sleep(2)
cyberpi.led.off()
¡Ejecuta el archivo! Tu PC tomará el control de la placa.
(Nota: Para que este modo funcione, la CyberPi debe estar conectada al PC todo el tiempo).

Opción 2: "Modo Subida" (Para que funcione sin el cable)
Si quieres meter el código dentro de la memoria de la CyberPi para que funcione con baterías y sin la computadora, el proceso es un poquito más técnico.

La CyberPi tiene por dentro un chip llamado ESP32 que funciona con MicroPython. Para meterle código desde VSC:

Ve a las extensiones de Visual Studio Code y busca una llamada Pymakr (es excelente para placas ESP32) o la extensión MicroPython IDE.

Conecta la CyberPi por USB.

Pymakr detectará el puerto COM (el puerto USB) donde está tu CyberPi y te abrirá una consola interactiva (REPL) en la parte inferior.

Podrás escribir tu código en un archivo main.py y usar el botón de "Upload" (Subir) de Pymakr para inyectar el código en la placa.