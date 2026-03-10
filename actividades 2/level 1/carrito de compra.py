# ==========================================
# PROYECTO: SIMULADOR DE CESTA DE COMPRA 🛒
# ==========================================

# 1. Inicialización de las listas (Sincronizadas por índice)
nombres_productos = []
precios_productos = []
opcion = ""

print("✨ BIENVENIDO AL SUPERMERCADO PYTHON 🐍 ✨")
print("Tu asistente para compras rápidas y organizadas.")

# 2. Bucle principal del programa
while opcion != "5":
    # Mostrar el menú interactivo
    print("\n" + "="*35)
    print("         MENÚ PRINCIPAL")
    print("="*35)
    print("1. ➕ AGREGAR un nuevo elemento")
    print("2. 🧺 MOSTRAR el contenido de la cesta")
    print("3. ❌ ELIMINAR un elemento")
    print("4. 💰 CALCULAR el total de la compra")
    print("5. 👋 RENUNCIAR (Salir)")
    print("="*35)
    
    opcion = input("Selecciona una opción (1-5): ")

    # --- OPCIÓN 1: AGREGAR ---
    if opcion == "1":
        nuevo_nombre = input("¿Qué producto quieres agregar?: ").capitalize()
        nuevo_precio = float(input(f"Precio para '{nuevo_nombre}': "))
        
        nombres_productos.append(nuevo_nombre)
        precios_productos.append(nuevo_precio)
        print(f"✅ ¡{nuevo_nombre} se ha guardado en tu cesta!")

    # --- OPCIÓN 2: MOSTRAR ---
    elif opcion == "2":
        print("\n--- 🧺 TU CESTA ACTUAL ---")
        if len(nombres_productos) == 0:
            print("⚠️ Tu cesta está vacía. ¡Agrega algo!")
        else:
            # Usamos un bucle for con range para mantener la sincronización
            for i in range(len(nombres_productos)):
                print(f"{i + 1}. {nombres_productos[i]} -> ${precios_productos[i]:.2f}")

    # --- OPCIÓN 3: ELIMINAR ---
    elif opcion == "3":
        if len(nombres_productos) == 0:
            print("⚠️ No hay productos para eliminar.")
        else:
            print("\n¿Qué número de producto deseas sacar?")
            for i in range(len(nombres_productos)):
                print(f"{i + 1}. {nombres_productos[i]}")
            
            # Pedimos el número y restamos 1 para que coincida con el índice de la lista
            indice_eliminar = int(input("Introduce el número de la lista: ")) - 1
            
            if 0 <= indice_eliminar < len(nombres_productos):
                borrado = nombres_productos.pop(indice_eliminar)
                precios_productos.pop(indice_eliminar)
                print(f"❌ Se eliminó '{borrado}' correctamente.")
            else:
                print("🚫 Ese número no existe en la lista.")

    # --- OPCIÓN 4: CALCULAR TOTAL ---
    elif opcion == "4":
        total_final = 0
        for p in precios_productos:
            total_final += p
        
        print("\n" + "*"*30)
        print(f"💰 TOTAL NETO: ${total_final:.2f}")
        print("*"*30)
        print(f"Cantidad de artículos: {len(nombres_productos)}")

    # --- OPCIÓN 5: RENUNCIAR ---
    elif opcion == "5":
        print("\n¡Gracias por preferirnos! ¡Nos vemos en la próxima compra! 👋✨")
    
    # --- GESTIÓN DE ERRORES ---
    else:
        print("❌ Esa opción no es válida. Por favor, marca del 1 al 5.")

print("\n--- PROGRAMA CERRADO CORRECTAMENTE ---")