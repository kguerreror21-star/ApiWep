import os
os.system("cls")

servicios_disponibles = {
    "Desarrollo": 2000,
    "Soporte": 500,
    "Consultoria": 200,
    "Auditoria": 1500
}


def validar_nombre(nombre):
    return nombre.replace(" ", "").isalpha()

def validar_id(id_cliente):
    return id_cliente.isdigit()

def validar_direccion(direccion):
    return direccion.replace(" ", "").isalnum()

def validar_email(email):
    return "@" in email and "." in email

def validar_telefono(telefono):
    return telefono.isdigit()

def registrar_cliente(id=None, nombre=None, email=None, direccion=None, telefono=None):

    if not validar_id(id):
        print(" Error: El ID debe ser numérico")
        return None

    if not validar_nombre(nombre):
        print(" Error: El nombre solo debe contener letras")
        return None

    if not validar_email(email):
        print(" Error: El email debe contener @ y .")
        return None

    if not validar_direccion(direccion):
        print(" Error: La dirección debe ser alfanumérica")
        return None

    if not validar_telefono(telefono):
        print(" Error: El teléfono debe ser numérico")
        return None

    return {
        "id": id,
        "nombre": nombre,
        "email": email,
        "direccion": direccion,
        "telefono": telefono
    }

def contratar_servicios(*args):
    servicios = []
    total = 0

    for nombre in args:
        if nombre in servicios_disponibles:
            precio = servicios_disponibles[nombre]
            servicios.append({"nombre": nombre, "precio": precio})
            total += precio

    return servicios, total

def calcular_total(total, cantidad_servicios, descuento=30):
    if cantidad_servicios % 2 == 0:
        total = total * (1 - descuento / 100)
    return total

def generar_factura(cliente, servicios):
    total = sum(s["precio"] for s in servicios)
    total_final = calcular_total(total, len(servicios))

    print("\n------ FACTURA ------")
    print(f"Cliente: {cliente['nombre']}")
    print("Servicios:")

    for s in servicios:
        print(f"- {s['nombre']}: ${s['precio']}")

    print(f"Cantidad de servicios: {len(servicios)}")
    print(f"Total original: ${total}")
    print(f"Total final: ${total_final}")


cliente = registrar_cliente (
    id=1,
    nombre="Carlos",
    email="carlos@email.com",
    direccion="calle #45",
    telefono="300-123"
)

servicios, total = contratar_servicios("Desarrollo", "Soporte")
generar_factura(cliente, servicios)

servicios, total = contratar_servicios(
    "Desarrollo",
    "Soporte",
    "Consultoria",
    "Auditoria"
)

generar_factura(cliente, servicios)
