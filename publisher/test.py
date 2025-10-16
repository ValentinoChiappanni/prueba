from paho.mqtt import client as mqtt_client # mosquitto.py is deprecated
import time
import random
import signal
import logging, sys
import os

#------------------------------------------------
# VARIABLES DE ENTORNO UTILIZADAS POR EL PROGRAMA
#------------------------------------------------

# MQTT_SERVER: NOMBRE DNS DEL SERVIDOR MQTT
SERVER = os.getenv('MQTT_SERVER')
# MQTT_PUB_TOPIC: TOPICO AL CUAL PUBLICA. EJEMPLO `casa/living/temp`
PUB_TOPIC = os.getenv('MQTT_PUB_TOPIC')
# MQTT_PUB_TOPIC: TOPICO AL CUAL SUBSCRIBE. EJEMPLO `casa/living/cmd/#`
SUB_TOPIC = os.getenv('MQTT_SUB_TOPIC')
# MQTT_USER: USUARIO DE CONEXION, PUEDE SER EN LBANOC SI EL SERVIDOR MQTT ADMITE CONECIONES ANONIMAS
USER = os.getenv('MQTT_USER')
# MQTT_PASSWORD: CONTRASEÑA DE USUARIO DE CONEXION, PUEDE SER EN LBANOC SI EL SERVIDOR MQTT ADMITE CONECIONES ANONIMAS
PASSWORD = os.environ.get('MQTT_PASSWORD')


class GracefulKiller:
  kill_now = False
  def __init__(self):
    signal.signal(signal.SIGINT, self.exit_gracefully)
    signal.signal(signal.SIGTERM, self.exit_gracefully)

  def exit_gracefully(self,signum, frame):
    self.kill_now = True


if __name__ == '__main__':
    logging.basicConfig(stream=sys.stdout, level=logging.DEBUG)
    killer = GracefulKiller()

    logging.info("BROKER " + SERVER)
    logging.info("PUB_TOPIC " + PUB_TOPIC)
    logging.info("SUB_TOPIC " + SUB_TOPIC)
    logging.info("USER " + USER)

    def on_connect(client, userdata, flags, rc, props):
        if rc == 0:
            logging.info("Connected to MQTT Broker!")
        else:
            logging.info("Failed to connect, return code %d\n", rc)

    def on_message(client, userdata, msg):
        print(f"Received `{msg.payload.decode()}` from `{msg.topic}` topic")

    client_id = f'python-mqtt-{random.randint(0, 1000)}'
    mqttc = mqtt_client.Client(mqtt_client.CallbackAPIVersion.VERSION2, USER)
    if USER != "" and PASSWORD!= "" :
        mqttc.username_pw_set(USER, PASSWORD)
    mqttc.on_connect = on_connect
    mqttc.on_message = on_message
    mqttc.subscribe(SUB_TOPIC)
    mqttc.connect(SERVER, 1883, 60)

    mqttc.loop_start()
    while True:
        result = mqttc.publish(PUB_TOPIC,random.randrange(-5, 35, 3))
        status = result[0]
        if status == 0:
            logging.info(f"Send data OK")
        else:
            logging.error(f"Send data failed")

        if killer.kill_now:
            break
        time.sleep(5)
