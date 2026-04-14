import cyberpi
import time

# Creamos una variable para guardar la cantidad de pasos y la empezamos en 0
pasos = 0

while True:
    # 1. Preguntamos: ¿Se acaba de sacudir la placa (dimos un paso)?
    if cyberpi.is_shake():
        
        # 2. Si es cierto, le sumamos 1 a nuestra variable de pasos
        pasos = pasos + 1
        
        # 3. Borramos la pantalla para que no se amontone el texto
        cyberpi.console.clear()
        
        # 4. Imprimimos la cantidad de pasos actual
        cyberpi.console.println("Pasos: " + str(pasos))
        
        # 5. ¡MUY IMPORTANTE! Una pausa de medio segundo. 
        # Esto evita que un solo paso se cuente 20 veces por accidente.
        time.sleep(0.5)