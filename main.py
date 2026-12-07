def mostrar_menu():
    print("\nMIBOLSILLO-APP FINANCIERA")
    print("===")
    print("FONDO DE EMPLEADOS UNIDOS")
    print("1. Registrar gasto")
    print("2. Listar gastos")
    print("3. Ver total gastado")
    print("4. Salir")
    print("===")


def registrar_gasto(gastos):
    descripcion = input("Descripción: ").strip()
    categoria = input("Categoría: ").strip()
    valor_texto = input("Valor: ").strip()

    if not descripcion or not categoria:
        print("Error: la descripción y la categoría no pueden estar vacías.")
        return

    try:
        valor = float(valor_texto)
    except ValueError:
        print("Error: el valor debe ser un número.")
        return

    if valor <= 0:
        print("Error: el valor debe ser mayor que cero")
        return
    
    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor
    }
    gastos.append(gasto)
    print(f'Gasto "{descripcion}" registrado correctamente.')



def listar_gastos(gastos):
    if not gastos:
        print("No hay gastos registrados.")
        return
    
    print("\n--- GASTOS REGISTRADOS ---")
    for i, gasto in enumerate(gastos, start=1):
        print(f"{i}. {gasto['descripcion']} | {gasto['categoria']} | ${gasto['valor']:.0f}")

def ver_total_gastado(gastos):
    total = 0
    for gasto in gastos:
        total += gasto["valor"]

    print(f"Gastos registrados: {len(gastos)}")
    print(f"Total gastado: ${total:,.0f}".replace(",", "."))


def main():
    gastos = []
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()
        print("=====")

        if opcion == "1":
            registrar_gasto(gastos)
        elif opcion == "2":
            listar_gastos(gastos)
        elif opcion == "3":
            ver_total_gastado(gastos)
        elif opcion == "4":
            print("Saliendo de MiBolsillo. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()