"""
Modulo de Modelos - Movimiento
Define el historial de cambios en el inventario
"""
from datetime import datetime
from enum import Enum

class TipoMovimiento(Enum):
    """Tipos de movimientos en el inventario."""
    ENTRADA = "Entrada"
    SALIDA = "Salida"
    AJUSTE = "Ajuste"
    CREACION = "Creación"

class Movimiento:
    """Representa un movimiento en el inventario."""
    
    _contador = 1
    
    def __init__(self, id_producto: int, tipo: TipoMovimiento, cantidad: int, 
                cantidad_anterior: int, cantidad_nueva: int, descripcion: str = ""):
        Movimiento._contador += 1
        self.id_movimiento = Movimiento._contador
        self.id_producto = id_producto
        self.tipo = tipo
        self.cantidad = cantidad
        self.cantidad_anterior = cantidad_anterior
        self.cantidad_nueva = cantidad_nueva
        self.descripcion = descripcion
        self.fecha = datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    
    def __str__(self) -> str:
        return (f"[{self.id_movimiento}] {self.tipo.value} - Producto ID: {self.id_producto} "
                f"| Cantidad: {self.cantidad} | {self.fecha}")