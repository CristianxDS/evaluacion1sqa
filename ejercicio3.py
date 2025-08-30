# Ejercicio 3: Patrones de Diseño para una cafetería 
from abc import ABC, abstractmethod

# Producto base
class Bebida(ABC):
    @abstractmethod
    def descripcion(self) -> str: ...
    @abstractmethod
    def costo(self) -> float: ...

# Productos concretos
class Cafe(Bebida):
    def descripcion(self): return "Café"
    def costo(self): return 1.50

class Te(Bebida):
    def descripcion(self): return "Té"
    def costo(self): return 1.20

class Jugo(Bebida):
    def descripcion(self): return "Jugo"
    def costo(self): return 1.80

# Creador (Factory Method)
class CreadorBebida(ABC):
    @abstractmethod
    def crear_bebida(self) -> Bebida: ...

class CreadorCafe(CreadorBebida):
    def crear_bebida(self): return Cafe()

class CreadorTe(CreadorBebida):
    def crear_bebida(self): return Te()

class CreadorJugo(CreadorBebida):
    def crear_bebida(self): return Jugo()

class Complemento(Bebida):
    def __init__(self, bebida: Bebida):
        self.bebida = bebida

class Leche(Complemento):
    def descripcion(self): return self.bebida.descripcion() + " + leche"
    def costo(self): return self.bebida.costo() + 0.30

class Azucar(Complemento):
    def descripcion(self): return self.bebida.descripcion() + " + azúcar"
    def costo(self): return self.bebida.costo() + 0.10

class Canela(Complemento):
    def descripcion(self): return self.bebida.descripcion() + " + canela"
    def costo(self): return self.bebida.costo() + 0.15

class Observador(ABC):
    @abstractmethod
    def actualizar(self, mensaje: str): ...

class Cajero(Observador):
    def __init__(self, nombre: str):
        self.nombre = nombre
    def actualizar(self, mensaje: str):
        print(f"[Cajero {self.nombre}] Notificación: {mensaje}")

class Pedido:
    def __init__(self, bebida: Bebida):
        self.bebida = bebida
        self.observadores: list[Observador] = []

    def suscribir(self, obs: Observador):
        self.observadores.append(obs)

    def _notificar(self, mensaje: str):
        for o in self.observadores:
            o.actualizar(mensaje)

    def preparar(self):
        self._notificar(f"Preparando {self.bebida.descripcion()}...")
        self._notificar(f"¡Pedido listo: {self.bebida.descripcion()} (${self.bebida.costo():.2f})!")


if __name__ == "__main__":
    # 1) Crear bebidas con Factory Method
    creador_cafe = CreadorCafe()
    creador_te = CreadorTe()
    creador_jugo = CreadorJugo()

    bebida1 = creador_cafe.crear_bebida()    
    bebida2 = creador_te.crear_bebida()      
    bebida3 = creador_jugo.crear_bebida()    

    # 2) Agregar complementos con Decorator
    bebida1 = Leche(Azucar(bebida1))         
    bebida2 = Canela(bebida2)               
    bebida3 = Azucar(Leche(bebida3))         

    # 3) Notificar al cajero con Observer cuando el pedido esté listo
    cajero = Cajero("Ana")

    pedido1 = Pedido(bebida1)
    pedido1.suscribir(cajero)

    pedido2 = Pedido(bebida2)
    pedido2.suscribir(cajero)

    pedido3 = Pedido(bebida3)
    pedido3.suscribir(cajero)

    # Preparar pedidos (se verán notificaciones en consola)
    pedido1.preparar()
    pedido2.preparar()
    pedido3.preparar()

    # Resumen simple
    print("\n--- RESUMEN ---")
    for b in [bebida1, bebida2, bebida3]:
        print(f"{b.descripcion():<30} -> ${b.costo():.2f}")

    print("\nANÁLISIS:")
    print("Factory Method separa la creación de bebidas del código que las usa.")
    print("Esto facilita agregar nuevas bebidas (p. ej., chocolate) sin tocar el resto del sistema.")
    print("Decorator permite sumar complementos (leche, azúcar, canela) en capas, combinando libremente sin crear mil clases.")
    print("Observer avisa automáticamente al cajero cuando un pedido está listo, evitando consultas constantes (polling).")
    print("En conjunto, el sistema es más mantenible (menos cambios al crecer) y escalable (agregar nuevas bebidas/complementos/observadores es directo).")
