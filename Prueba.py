from colorama import Fore, Style 


inventory = {
    1: {"title": "Cien Años de Soledad", "author": "Gabriel García Márquez", "category": "Novela", "price": 25.0, "stock": 10},
    2: {"title": "El Quijote", "author": "Miguel de Cervantes", "category": "Clásico", "price": 30.0, "stock": 8},
    3: {"title": "1984", "author": "George Orwell", "category": "Distopía", "price": 20.0, "stock": 15},
    4: {"title": "Ficciones", "author": "Jorge Luis Borges", "category": "Cuentos", "price": 18.0, "stock": 12},
    5: {"title": "La Metamorfosis", "author": "Franz Kafka", "category": "Narrativa", "price": 15.0, "stock": 20},
}

# sells record
sales = []

# validations

def validate_positive(value, dtype=float):
    try:
        number = dtype(value)
        if number < 0:
            raise ValueError
        return number
    except:
        print("Valor invalido, debe ser un numero positivo.")
        return None

def pause():
    input("PRESIONE ENTERN PARA COMTINUAR")

# Look inventary

def register_product():
    print(Fore.LIGHTMAGENTA_EX+ "REGISTRO DE PRODUCTOS")
    title = input("Titulo: ").strip()
    author = input("Autor: ").strip()
    category = input("Categoría: ").strip()

    price = validate_positive(input("Precio: "), float)
    if price is None: return

    stock = validate_positive(input("Stock: "), int)
    if stock is None: return

    new_id = max(inventory.keys()) + 1
    inventory[new_id] = {
        "title": title,
        "author": author,
        "category": category,
        "price": price,
        "stock": stock
    }

    print(Fore.GREEN+ "Producto registrado con ID:", new_id)
    pause()

def view_products():
    print("LIBRERIA")
    for pid, p in inventory.items():
        print(f"[{pid}] {p['title']} - {p['author']} - ${p['price']} - Stock: {p['stock']}")
    pause()

def update_product():
    print("ACTUALIZAR PRODUCTOS ")
    try:
        pid = int(input("Ingrese ID del producto: "))
        if pid not in inventory:
            print("producto no encontrado.")
            return
    except:
        print("ID invalido.")
        return

    product = inventory[pid]
    print(Fore.RED+ "Dejar vacío para no cambiar.")

    title = input(f"Título ({product['title']}): ").strip()
    author = input(f"Autor ({product['author']}): ").strip()
    category = input(f"Categoría ({product['category']}): ").strip()

    price = input(f"Precio ({product['price']}): ").strip()
    stock = input(f"Stock ({product['stock']}): ").strip()

    if title: product["title"] = title
    if author: product["author"] = author
    if category: product["category"] = category
    if price:
        new = validate_positive(price, float)
        if new: product["price"] = new
    if stock:
        new = validate_positive(stock, int)
        if new: product["stock"] = new

    print("producto actualizado.")
    pause()

def delete_product():
    print(Fore.RED+ "ELIMINAR LIBRO")
    try:
        pid = int(input("ID del producto: "))
        if pid not in inventory:
            print("producto no encontrado.")
            return
        inventory.pop(pid)
        print("producto eliminado.")
    except:
        print("ID invalido.")
    pause()

# sells record

def register_sale():
    print("\n--- Registrar Venta ---")
    customer = input("Cliente: ").strip()
    if not customer:
        print("Cliente no puede estar vacío.")
        return

    try:
        pid = int(input("ID del producto: "))
        if pid not in inventory:
            print("Producto no encontrado.")
            return
    except:
        print("ID invalido.")
        return

    product = inventory[pid]

    quantity = validate_positive(input("Cantidad: "), int)
    if quantity is None: return

    if quantity > product["stock"]:
        print("stock insuficiente.")
        return

    discount = validate_positive(input("Descuento (%): "), float)
    if discount is None: return

    date = input("Fecha (DD/MM/AAAA): ").strip()

    # refresh the stock
    product["stock"] -= quantity

    # add sell
    sale = {
        "customer": customer,
        "product": product["title"],
        "author": product["author"],
        "quantity": quantity,
        "unit_price": product["price"],
        "discount": discount,
        "date": date
    }

    sales.append(sale)

    print("venta registrada.")
    pause()

def view_sales():
    print("REGISTRO DE VENTAS")
    for s in sales:
        print(f"{s['date']} - {s['customer']} compró {s['quantity']} de '{s['product']}' con {s['discount']}% desc.")
    pause()

# reports

def report_top_products():
    print("TOP 3 LIBROS MAS VENDIDOS")
    count = {}

    for s in sales:
        title = s["product"]
        count[title] = count.get(title, 0) + s["quantity"]

    top = sorted(count.items(), key=lambda x: x[1], reverse=True)[:3]

    for product, qty in top:
        print(f"{product}: {qty} unidades vendidas")

    pause()

def report_by_author():
    print("VENTAS POR AUTOR")
    authors = {}

    for s in sales:
        authors[s["author"]] = authors.get(s["author"], 0) + (s["unit_price"] * s["quantity"])

    for author, total in authors.items():
        print(f"{author}: ${total:.2f}")

    pause()

def report_income():
    print("INGRESOS")

    gross = sum(s["unit_price"] * s["quantity"] for s in sales)
    net = sum(s["unit_price"] * s["quantity"] * (1 - s["discount"] / 100) for s in sales)

    print(f"Ingreso Bruto: ${gross:.2f}")
    print(f"Ingreso Neto:  ${net:.2f}")

    pause()

# Main menu

def menu():
    while True:
        print("LIBRERIA")
        print("1. Registrar producto")
        print("2. Consultar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Registrar venta")
        print("6. Consultar ventas")
        print("7. Reporte: Top 3 productos más vendidos")
        print("8. Reporte: Ventas por autor")
        print("9. Reporte: Ingresos")
        print("0. Salir")

        option = input("Seleccione una opcion: ")

        if option == "1": register_product()
        elif option == "2": view_products()
        elif option == "3": update_product()
        elif option == "4": delete_product()
        elif option == "5": register_sale()
        elif option == "6": view_sales()
        elif option == "7": report_top_products()
        elif option == "8": report_by_author()
        elif option == "9": report_income()
        elif option == "0":
            print("saliendo del sistema...")
            break
        else:
            print("Opcion invalida")

# star
menu()

