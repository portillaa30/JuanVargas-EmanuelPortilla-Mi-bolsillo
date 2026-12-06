def mostrar_menu():
    print("\nMIBOLSILLO")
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

    try:
        valor = float(valor_texto)
    except ValueError:
        print("Error: el valor debe ser un número.")
        return

    gasto = {
        "descripcion": descripcion,
        "categoria": categoria,
        "valor": valor
    }
    gastos.append(gastos)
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
            print(registrar_gasto(gastos))
        elif opcion == "2":
            print(listar_gastos(gastos))
        elif opcion == "3":
            print("Función de ver total gastado en construcción.")
        elif opcion == "4":
            print("Saliendo de MiBolsillo. ¡Hasta pronto!")
            break
        else:
            print("Opción no válida. Intente nuevamente.")


if __name__ == "__main__":
    main()