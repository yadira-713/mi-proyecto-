"""
Modulo de Utilidades - Formatadores
Define funciones para formatear y presentar datos
"""

from typing import List, Dict, Any
from ..models.producto import Producto

class Formateadores:
    """Clase con metodos estaticos para formatear datos."""
    
    @staticmethod
    def formatear_precio(precio: float) -> str:
        """Formatea precio con simbolo de moneda."""
        return f"${precio:.2f}"
    
    @staticmethod
    def formatear_producto_tabla(producto: Producto) -> str:
        """Formatea producto para visualizacion en tabla."""
        return (f"| {producto.id_producto:>6} | {producto.nombre::<20} | "
                f"{producto.precio:>8.2f} | {producto.cantidad:>6} | "
                f"{producto.calcular_valor_total():>10.2f} |")
        
    @staticmethod
    def formatear_lista_productos(productos: List[Producto]) -> str:
        """Formatear lista de productos para visualizacion."""
        if not productos:
            return "No hay productos para mostrar"
        
        encabezado = "|   ID   |        Nombre        |  Precio  | Stock  | Valor Total |"
        separador = "-" * 80
        filas = [Formateadores.formatear_producto_tabla(p) for p in productos]
        
        return f"\n{separador}\n{encabezado}\n{separador}\n" + "\n".join(filas) + f"\n{separador}"
    
    @staticmethod
    def formatear_reporte(reporte: Dict[str, Any]) -> str:
        """Formatea reporte para visualizacion."""
        output = "\n" + "=" * 60 + "\n"
        output += "              REPORTE DE INVENTARIO\n"
        output += "=" * 60  + "\n"
        output += f"Fecha: {reporte['fecha_generacion']}\n\n"
        output += f"Total de Productos: {reporte['total_productos']}\n"
        output += f"Total de Items en Stock: {reporte['total_items']}\n"
        output += f"Valor Total del Inventario: ${reporte['valor_total']:.2f}\n\n" 
        
        if reporte['producto_mas_caro']:
            output += f"Producto Mas Caro: {reporte['producto_mas_caro'].nombre} "
            output += f"(${reporte['producto_mas_caro'].precio:.2f})\n"
            
        if reporte['producto_mas_barato']:
            output += f"Producto Mas Barato: {reporte['producto_mas_barato'].nombre} "
            output += f"(${reporte['producto_mas_barato'].precio:.2f})\n"
            
        output += f"\nProductos Bajo Stock: {len(reporte['productos_bajo_stock'])}\n"
        output += "=" * 60  + "\n"
        
        return output
    
    @staticmethod
    def formatear_historial(movimientos: List) -> str:
        """Formatea el historial de movimientos."""
        if not movimientos:
            return "\nNo hay movimientos registrados"
        
        output = "\n" + "=" * 90 + "\n"
        output += "                       HISTORIAL DE MOVIMIENTOS\n"
        output += "=" * 90 + "\n"
        output += "| ID | Tipo      | ID Prod | Cantidad | Anterior | Nueva | Fecha               |\n"
        output += "-" * 90 + "\n"
        
        for m in movimientos:
            output += (f"| {m.id_movimiento:>2} | {m.tipo.value:<9} | "
                    f"{m.id_producto:>7} | {m.cantidad:>8} | "
                    f"{m.cantidad_anterior:>8} | {m.cantidad_nueva:>5} | "
                    f"{m.fecha:<19} |\n")
        
        output += "=" * 90 + "\n"
        return output