cantidad_ventas = int(input("¿Cuántas ventas desea registrar?: "))
total_general = 0

for i in range(cantidad_ventas):
    print("\nVenta", i + 1)

    producto = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    cantidad = int(input("Ingrese la cantidad vendida: "))

    if precio <= 0 or cantidad <= 0:
        print("Precio o cantidad inválida. Esta venta no se registra.")
    else:
        subtotal = precio * cantidad
        total_general += subtotal

        print("Producto:", producto)
        print("Subtotal:", subtotal)

print("\nTotal general vendido:", total_general)