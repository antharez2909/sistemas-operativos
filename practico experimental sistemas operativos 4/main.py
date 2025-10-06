import random
import time


# ===============================
# CLASE PRINCIPAL: GESTIÓN DE MEMORIA
# ===============================
class Memoria:
    def __init__(self, tamanio):
        # Inicializa la memoria con bloques vacíos (None)
        self.tamanio = tamanio
        self.memoria = [None] * tamanio

    # Método para asignar bloques contiguos de memoria a un proceso
    def asignar(self, proceso, tamanio_requerido):
        for i in range(self.tamanio - tamanio_requerido + 1):
            # Verifica si los bloques contiguos están libres
            if all(self.memoria[i + j] is None for j in range(tamanio_requerido)):
                # Asigna los bloques al proceso
                for j in range(tamanio_requerido):
                    self.memoria[i + j] = proceso
                print(f"✅ {proceso} asignó {tamanio_requerido} bloques de memoria.")
                return True

        print(f"❌ {proceso} no pudo asignar memoria. No hay suficiente espacio contiguo.")
        return False

    # Método para liberar los bloques de memoria usados por un proceso
    def liberar(self, proceso):
        for i in range(self.tamanio):
            if self.memoria[i] == proceso:
                self.memoria[i] = None
        print(f"🔄 {proceso} ha liberado su memoria.")

    # Mostrar el estado actual de la memoria
    def mostrar_memoria(self):
        print("\n📊 Estado actual de la memoria:")
        print(self.memoria)
        print("-" * 50)


# ===============================
# FUNCIÓN QUE SIMULA UN PROCESO
# ===============================
def proceso(nombre, memoria):
    tamanio_requerido = random.randint(1, 5)  # Bloques aleatorios requeridos
    print(f"\n➡️ {nombre} está solicitando {tamanio_requerido} bloques de memoria...")

    if memoria.asignar(nombre, tamanio_requerido):
        # Simula que el proceso se ejecuta por un tiempo
        time.sleep(random.randint(1, 3))
        # Libera la memoria al finalizar
        memoria.liberar(nombre)
        # Tiempo entre procesos
        time.sleep(random.randint(1, 2))


# ===============================
# FUNCIÓN PRINCIPAL DE SIMULACIÓN
# ===============================
def gestionar_memoria():
    print("=== SIMULACIÓN DE GESTIÓN DE MEMORIA CON BLOQUES FIJOS ===\n")

    # Crear memoria con 10 bloques
    memoria = Memoria(10)

    # Lista de procesos simulados
    procesos = ['Proceso-A', 'Proceso-B', 'Proceso-C', 'Proceso-D', 'Proceso-E']

    # Ejecución aleatoria de procesos
    for _ in range(5):
        proceso_nombre = random.choice(procesos)
        proceso(proceso_nombre, memoria)
        memoria.mostrar_memoria()

    print("\n🧩 Simulación finalizada. Observa la fragmentación externa en los bloques liberados.")


# ===============================
# EJECUCIÓN DEL PROGRAMA
# ===============================
if __name__ == "__main__":
    gestionar_memoria()
