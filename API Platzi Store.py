import requests

base_url = "https://api.escuelajs.co/api/v1/"

def mostrar_menu():
    print("\n" + "="*50)
    print("           GESTOR DE PRODUCTOS API")
    print("="*50)
    print("1. Consultar productos (con límite)")
    print("2. Consultar producto por ID")
    print("3. Crear nuevo producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Salir")
    print("="*50)

def read_1():
    limit = int(input("Cuántos productos desea ver: "))
    response = requests.get(f"{base_url}products?limit={limit}&offset=0")
    datos = response.json()
    print(f"\nGET PRODUCTS - Código: {response.status_code}")
    for i, p in enumerate(datos, 1):
        print(f"\n--- Producto {i} ---")
        print(f"ID: {p['id']}")
        print(f"Nombre: {p['title']}")
        print(f"Precio: ${p['price']}")
        print(f"Descripción: {p['description']}")

def read_2():
    id_producto = int(input("Digite la ID del producto: "))
    response = requests.get(f"{base_url}products/{id_producto}")
    if response.status_code == 200:
        datos = response.json()
        print(f"\nGET PRODUCT BY ID - Código: {response.status_code}")
        print(f"ID: {datos['id']}")
        print(f"Nombre: {datos['title']}")
        print(f"Precio: ${datos['price']}")
        print(f"Descripción: {datos['description']}")
    else:
        print(f"Error: Producto no encontrado. Código: {response.status_code}")

def create():
    nombre = input("Nombre del producto: ")
    precio = int(input("Precio del producto: "))
    descripcion = input("Descripción del producto: ")
    categoria_id = int(input("Categoría ID: "))
    imagen = input("URL de la imagen: ")
    
    new_product = {
        "title": nombre,
        "price": precio,
        "description": descripcion,
        "categoryId": categoria_id,
        "images": [imagen]
    }
    
    response = requests.post(f"{base_url}products", json=new_product)
    datos = response.json()
    print(f"\nPOST - Código: {response.status_code}")
    print(f"ID: {datos['id']}")
    print(f"Nombre: {datos['title']}")
    print(f"Precio: ${datos['price']}")
    print(f"Descripción: {datos['description']}")

def update():
    id_producto = input("ID del producto a actualizar: ")
    nombre = input("Nuevo nombre: ")
    precio = int(input("Nuevo precio: "))
    descripcion = input("Nueva descripción: ")
    imagen = input("Nueva URL de imagen: ")
    
    product_updated = {
        "title": nombre,
        "price": precio,
        "description": descripcion,
        "images": [imagen]
    }
    
    response = requests.put(f"{base_url}products/{id_producto}", json=product_updated)
    datos = response.json()
    print(f"\nPUT - Código: {response.status_code}")
    print("Producto actualizado")

def delete():
    id_producto = input("ID del producto a eliminar: ")
    response = requests.delete(f"{base_url}products/{id_producto}")
    print(f"\nDELETE - Código: {response.status_code}")
    if response.status_code == 200:
        print("Producto eliminado exitosamente")
    else:
        print("Error al eliminar el producto")

# Programa principal
option = 0
while option != 6:
    mostrar_menu()
    option = int(input("Seleccione una opción (1-6): "))
    
    if option == 1:
        read_1()
    elif option == 2:
        read_2()
    elif option == 3:
        create()
    elif option == 4:
        update()
    elif option == 5:
        delete()
    elif option == 6:
        print("\n¡Gracias por usar el Gestor de Productos!")
        print("¡Hasta luego!")
    else:
        print("Error: Digite un valor válido (1-6)")

print("Programa terminado.")