import threading
import time
import random
import queue
import os

CARPETA_RESPALDO = "respaldo_imagenes"

class ProcesadorImagenesSatelitales:
    def __init__(self, num_productores=3, num_consumidores=2, tamano_buffer=50):
        self.buffer = queue.Queue(maxsize=tamano_buffer) # buffer FIFO
        self.num_productores = num_productores
        self.num_consumidores = num_consumidores
        self.hilos_productores = []
        self.hilos_consumidores = []
        self.evento_detener = threading.Event()

        # Crear carpeta de respaldo
        os.makedirs(CARPETA_RESPALDO, exist_ok=True)

    # ----------------------------
    # GUARDAR EN DISCO
    # ----------------------------
    def guardar_en_disco(self, imagen):
        ruta = os.path.join(CARPETA_RESPALDO, f"{imagen}.txt")
        with open(ruta, "w") as f:
            f.write(imagen)

    # ----------------------------
    # PRODUCTOR
    # ----------------------------
    def productor(self, id_productor):
        while not self.evento_detener.is_set():
            time.sleep(random.uniform(0.1, 2.0))

            imagen = f"Imagen_{id_productor}_{int(time.time())}_{random.randint(1000, 9999)}"

            try:
                self.buffer.put(imagen, timeout=1)
                print(f"Productor {id_productor}: Guardó {imagen} en buffer")

            except queue.Full:
                print(f"Productor {id_productor}: Buffer lleno → guardando en disco {imagen}")
                self.guardar_en_disco(imagen)

    # ----------------------------
    # CONSUMIDOR
    # ----------------------------
    def consumidor(self, id_consumidor):
        while not self.evento_detener.is_set():
            try:
                imagen = self.buffer.get(timeout=1)

                print(f"Consumidor {id_consumidor}: Procesando {imagen}")
                time.sleep(random.uniform(1.0, 5.0))
                print(f"Consumidor {id_consumidor}: Finalizó {imagen}")

                self.buffer.task_done()

            except queue.Empty:
                continue

    # ----------------------------
    # RECUPERAR DESDE DISCO
    # ----------------------------
    def recuperar_respaldo(self):
        while not self.evento_detener.is_set():
            archivos = os.listdir(CARPETA_RESPALDO)

            for archivo in archivos:
                ruta = os.path.join(CARPETA_RESPALDO, archivo)

                try:
                    # Quitamos ".txt"
                    imagen = archivo.replace(".txt", "")

                    self.buffer.put(imagen, timeout=1)
                    os.remove(ruta)

                    print(f"[RECUPERADO] {imagen} volvió al buffer")

                except queue.Full:
                    break  # si el buffer sigue lleno, intentamos luego

            time.sleep(2)

    # ----------------------------
    # INICIAR SISTEMA
    # ----------------------------
    def iniciar(self):
        # Productores
        for i in range(self.num_productores):
            hilo = threading.Thread(target=self.productor, args=(i+1,))
            hilo.daemon = True
            self.hilos_productores.append(hilo)
            hilo.start()

        # Consumidores
        for i in range(self.num_consumidores):
            hilo = threading.Thread(target=self.consumidor, args=(i+1,))
            hilo.daemon = True
            self.hilos_consumidores.append(hilo)
            hilo.start()

        # Recuperador
        hilo_recuperador = threading.Thread(target=self.recuperar_respaldo)
        hilo_recuperador.daemon = True
        hilo_recuperador.start()

        print("Sistema iniciado: productores, consumidores y recuperación activa.")

    # ----------------------------
    # DETENER SISTEMA
    # ----------------------------
    def detener(self):
        self.evento_detener.set()
        print("Sistema detenido.")

    # ----------------------------
    # EJECUTAR SIMULACIÓN
    # ----------------------------
    def ejecutar_simulacion(self, duracion=30):
        self.iniciar()
        time.sleep(duracion)
        self.detener()


# ----------------------------
# MAIN
# ----------------------------
if __name__ == "__main__":
    procesador = ProcesadorImagenesSatelitales(
        num_productores=3,
        num_consumidores=2,
        tamano_buffer=50
    )

    procesador.ejecutar_simulacion(duracion=30)