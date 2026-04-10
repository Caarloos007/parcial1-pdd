# Procesador Concurrente de Imágenes Satelitales

## Descripción

Este proyecto simula un sistema de procesamiento de imágenes satelitales en tiempo real utilizando concurrencia en Python.

El sistema está diseñado para manejar la llegada constante e impredecible de imágenes, evitando la pérdida de datos mediante un buffer y un mecanismo de respaldo en disco.

---

## Características principales

* Concurrencia mediante hilos (threading)
* Múltiples productores (simulan satélites)
* Múltiples consumidores (procesan imágenes)
* Buffer FIFO con capacidad limitada (queue.Queue)
* Almacenamiento en disco cuando el buffer está lleno
* Recuperación automática de imágenes desde disco
* Control de ejecución mediante eventos (threading.Event)

---

## Arquitectura

El sistema sigue el patrón Productor-Consumidor:

1. Productores
   Generan imágenes de forma aleatoria e intentan almacenarlas en el buffer.

2. Buffer (cola FIFO)
   Almacena temporalmente las imágenes pendientes con un tamaño máximo.

3. Consumidores
   Procesan imágenes desde el buffer.

4. Sistema de respaldo
   Si el buffer está lleno, las imágenes se guardan en disco.
   Un hilo recuperador reinyecta estas imágenes cuando hay espacio disponible.

---

## Flujo del sistema

```
Productores → Buffer → Consumidores
       ↓
   (si está lleno)
       ↓
     Disco → Recuperador → Buffer → Consumidores
```

---

## Ejecución

### Requisitos

* Python 3.x

### Ejecutar el programa

```bash
python procesador.py
```

---

## Configuración

Puedes modificar los parámetros en el main:

```python
procesador = ProcesadorImagenesSatelitales(
    num_productores=3,
    num_consumidores=2,
    tamano_buffer=50
)
```

### Parámetros

* num_productores: número de generadores de imágenes
* num_consumidores: número de procesadores
* tamano_buffer: capacidad máxima de la cola

---

## Consideraciones

* Si los productores generan más rápido que los consumidores, el buffer se llena y las imágenes se almacenan en disco.
* Si el sistema está saturado, la recuperación de imágenes desde disco puede retrasarse.

---

## Posibles mejoras

* Uso de bases de datos en lugar de archivos
* Implementación con asyncio
* Sistema distribuido (colas como Kafka o RabbitMQ)
* Monitorización y métricas en tiempo real

---

## Conclusión

El sistema garantiza que no se pierdan imágenes incluso bajo alta carga, gracias a la combinación de buffer en memoria y almacenamiento persistente.
