"""
Modulo de Repositorio -  Inventario
Define las interfaces y servicios de acceso a datos
"""

from abc import ABC, abstractmethod
from typing import List, Optional, Dict
from ..models.producto import Producto, Categoria
from ..models.movimiento import Movimiento, TipoMovimiento

class IRepositorio(ABC):
    """Interfaz para el repositorio de productos."""
    
    @abstractmethod
    def agregar(self, producto: Producto) -> bool:
        """Agrega un producto."""
        pass
    
    @abstractmethod
    def obtener(self, id_producto: int) -> Optional[Producto]:
        """Obtiene un producto por ID"""
        pass
    
    @abstractmethod
    def obtener_todos(self) -> List[Producto]:
        """Obtiene todos los productos."""
        pass
    
    @abstractmethod
    def eliminar(self, id_producto: int) -> bool:
        """Elimina un producto."""
        pass
    
class RepositorioMemoria(IRepositorio):
    """
    Imprementacion del repositorio en memoria.
    Almacena productos en una lista (diccionario).
    """
    
    def __init__(self):
        """Inicializa el repositorio en memoria."""
        self._productos: Dict[int, Producto] = {}
        
    def agregar(self, producto: Producto) -> bool:
        """Agrega un producto al repositorio"""
        if producto.id_producto in self._productos:
            raise ValueError(f"El producto con ID {producto.id_producto} ya existe")
        self._productos[producto.id_producto] = producto
        return True
    
    def obtener(self, id_producto: int) -> Optional[Producto]:
        """Obtiene un producto por ID"""
        return self._productos.get(id_producto)
    
    def obtener_todos(self) -> List[Producto]:
        """Obtiene todos los productos."""
        return list(self._productos.values())
    
    def eliminar(self, id_producto: int) -> bool:
        """Elimina un producto del repositorio."""
        if id_producto in self._productos:
            del self._productos[id_producto]
            return True
        return False
        
    def obtener_por_categoria(self, categoria: Categoria) -> List[Producto]:
        """Obtiene productos por categoria."""
        return [p for  p in self._productos.values() if p.categoria == categoria]
    
class Inventario:
    """
    Gestor del inventario de productos.
    Responsable de la logica de negocio.
    """
    
    def __init__(self, repositorio: IRepositorio):
        """Inicializa el inventario."""
        self.repositorio = repositorio
        self.historial: List[Movimiento] = []
        
    def agregar_producto(self, nombre: str, descripcion: str, precio: float, cantidad: int, categoria: Categoria) -> Producto:
        """Agrega un nuevo producto el inventario."""
        producto = Producto(nombre, descripcion, precio, cantidad, categoria)
        self.repositorio.agregar(producto)
        
        # Registrar movimiento
        movimiento = Movimiento(
            producto.id_producto, 
            TipoMovimiento.CREACION, 
            cantidad, 
            0, 
            cantidad,
            f"Producto creado: {nombre}"
        )
        self.historial.append(movimiento)
        
        return producto
    
    def aumentar_stock(self, id_producto: int, cantidad: int) -> bool:
        """Aumenta el stock de un producto."""
        producto = self.repositorio.obtener(id_producto)
        if not producto:
            raise ValueError(f"Producto con ID {id_producto} no existe")
        
        cantidad_anterior = producto.cantidad
        producto.actualizar_cantidad(producto.cantidad + cantidad)
        
        # Registrar movimiento
        movimiento = Movimiento(
            id_producto,
            TipoMovimiento.ENTRADA,
            cantidad,
            cantidad_anterior,
            producto.cantidad,
            "Aumento de stock"
        )
        self.historial.append(movimiento)
        
        return True
    
    def disminuir_stock(self, id_producto: int, cantidad: int) -> bool:
        """Disminuye el stock de un producto (venta)."""
        producto = self.repositorio.obtener(id_producto)
        if not producto:
            raise ValueError(f"Producto con ID {id_producto} no existe")
        if producto.cantidad < cantidad:
            raise ValueError(f"Stock insuficiente. Disponible: {producto.cantidad}")
        
        cantidad_anterior = producto.cantidad
        producto.actualizar_cantidad(producto.cantidad - cantidad)
        
        # Registrar movimiento
        movimiento = Movimiento(
            id_producto,
            TipoMovimiento.SALIDA,
            cantidad,
            cantidad_anterior,
            producto.cantidad,
            "Venta registrada"
        )
        self.historial.append(movimiento)
        
        return True
    
    def obtener_productos_bajo_stock(self, limite: int = 10) -> List[Producto]:
        """Obtiene productos con stock bajo."""
        return [p for p in self.repositorio.obtener_todos() if p.cantidad <= limite]
    
    def obtener_historial(self, id_producto: int = None) -> List[Movimiento]:
        """Obtiene el historial de movimientos."""
        if id_producto:
            return [m for m in self.historial if m.id_producto == id_producto]
        return self.historial