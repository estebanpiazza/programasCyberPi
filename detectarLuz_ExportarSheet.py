import cyberpi
import time
import urequests

# --- CONFIGURACIÓN ---
WIFI_SSID = "TU_WIFI"
WIFI_PASS = "TU_PASSWORD"
# La URL de tu Google Apps Script
URL_SCRIPT = "https://script.google.com/macros/s/TU_ID/exec"

# --- CONECTAR WIFI (Usando el módulo oficial) ---
cyberpi.wifi.connect(WIFI_SSID, WIFI_PASS)

cyberpi.display.clear()
while not cyberpi.wifi.is_connect():
    cyberpi.display.show_label("Conectando WiFi...", 16, "center")
    time.sleep(0.5)

cyberpi.display.show_label("¡Conectado!", 16, "center")
time.sleep(1)

# --- BUCLE PRINCIPAL ---
while True:
    try:
        # 1. Leer Luz (Sensor integrado)
        valor_luz = cyberpi.get_brightness()
        
        # 2. Mostrar en pantalla del CyberPi
        cyberpi.console.clear()
        cyberpi.console.println("Enviando Datos...")
        cyberpi.console.println("Luz: " + str(valor_luz))

        # 3. Enviar a Google Sheets
        # El Apps Script espera el parámetro "luz"
        url_final = URL_SCRIPT + "?luz=" + str(valor_luz)
        res = urequests.get(url_final)
        
        # 4. Feedback visual con los LEDs
        cyberpi.led.on(0, 255, 0) # Verde al enviar
        time.sleep(0.5)
        cyberpi.led.off()
        
        res.close() # Importante cerrar la conexión
        
    except Exception as e:
        cyberpi.console.println("Error: " + str(e))
        cyberpi.led.on(255, 0, 0) # Rojo si hay error

    time.sleep(5) # Frecuencia de muestreo
