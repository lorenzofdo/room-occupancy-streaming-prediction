import time
import json
import random
import datetime
from kafka import KafkaProducer

# Configuración
TOPIC = 'room_data'  # Nuevo nombre de tópico para este caso de uso
BROKER = 'localhost:9092'

print(f"🌡️ Iniciando simulador de sensores IoT hacia {BROKER}...")

try:
    producer = KafkaProducer(bootstrap_servers=[BROKER])
except Exception as e:
    print(f"❌ Error al conectar: {e}")
    print("Asegúrate de que Docker está corriendo ('docker-compose up').")
    exit()

try:
    while True:
        # Generamos datos aleatorios basados en los rangos reales de tu CSV
        # Simulamos dos estados: "Sala Vacía" (Luz baja, CO2 bajo) y "Sala Llena"

        estado = random.choice(["VACIA", "LLENA"])

        if estado == "VACIA":
            light = random.uniform(0, 50)       # Luz apagada o muy baja
            co2 = random.uniform(400, 600)      # CO2 nivel base
            temp = random.uniform(19, 21)       # Más fresco
        else:
            light = random.uniform(400, 1000)   # Luz encendida
            co2 = random.uniform(600, 1500)     # Gente respirando
            temp = random.uniform(21, 24)       # Calor humano

        sensor_data = {
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "Temperature": round(temp, 2),
            "Humidity": round(random.uniform(16, 40), 2),
            "Light": round(light, 2),
            "CO2": round(co2, 2),
            "HumidityRatio": round(random.uniform(0.0026, 0.0065), 6)
        }

        # Enviar a Kafka
        producer.send(TOPIC, json.dumps(sensor_data).encode('utf-8'))

        print(f"Enviado: {estado} | Luz: {sensor_data['Light']} | CO2: {sensor_data['CO2']}")
        time.sleep(0.1)

except KeyboardInterrupt:
    print("\n🛑 Simulador de sensores detenido.")
    producer.close()