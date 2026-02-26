import os
os.system("cls")

def confirmar(pedido):
    print("Pedido confirmado ✔")
    print(pedido)

def sistema_pedidos(*productos, precio_base=10, callback=None, **cliente):
    total = len(productos) * precio_base
    
    pedido = {
        "cliente": cliente,
        "productos": productos,
        "total": total
    }
    
    if callback:
        callback(pedido)

# Ejemplo de uso
sistema_pedidos(
    "Hamburguesa", "Papas", "Gaseosa",
    precio_base=12,
    callback=confirmar,
    nombre="Carlos",
    direccion="Centro",
    telefono="123456"
)
