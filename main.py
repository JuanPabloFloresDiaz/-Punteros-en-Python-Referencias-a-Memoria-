"""
Ejercicio: "Punteros" en Python (Referencias a Memoria)

1. Crea una lista notas = [60, 70, 80, 90].
2. Usa otra variable para referenciar la lista y modifica los valores.
3. Comprueba con id() si ambas variables apuntan al mismo objeto.
4. Usa copy.deepcopy para crear una copia independiente y demuestra que al
   modificarla no cambia la lista original.

Este programa permite al usuario interactuar con el ejercicio de manera dinámica.
"""
from Validaciones import Validaciones
from Teclado import Teclado
import copy
# Función para mostrar el menú
def mostrar_menu():
    """Muestra el menú principal del programa"""
    print("\n" + "="*60)
    print("  EJERCICIO: REFERENCIAS A MEMORIA EN PYTHON")
    print("="*60)
    print("1. Demostración básica del ejercicio")
    print("2. Modificar notas interactivamente")
    print("3. Demostrar diferencia entre referencia y copia")
    print("4. Comparar IDs de memoria")
    print("5. Salir")
    print("="*60)
# Función para la demostración básica
def demostracion_basica():
    """Ejecuta la demostración básica del ejercicio"""
    print("\n--- DEMOSTRACIÓN BÁSICA ---")
    
    # Paso 1: Crear lista inicial
    notas = [60, 70, 80, 90]
    print(f"1. Lista original creada: {notas}")
    print(f"   ID de memoria: {id(notas)}")
    
    # Paso 2: Crear referencia y modificar
    notas_referencia = notas
    print(f"\n2. Creando referencia: notas_referencia = notas")
    print(f"   ID de la referencia: {id(notas_referencia)}")
    print(f"   ¿Misma dirección de memoria? {id(notas) == id(notas_referencia)}")
    
    # Modificar através de la referencia
    notas_referencia[0] = 100
    print(f"\n3. Modificando notas_referencia[0] = 100")
    print(f"   Lista original: {notas}")
    print(f"   Lista referencia: {notas_referencia}")
    print("   → Ambas cambian porque apuntan al mismo objeto!")
    
    # Paso 4: Crear copia independiente
    notas_copia = copy.deepcopy(notas)
    print(f"\n4. Creando copia independiente con deepcopy()")
    print(f"   ID de la copia: {id(notas_copia)}")
    print(f"   ¿Misma dirección que original? {id(notas) == id(notas_copia)}")
    
    # Modificar la copia
    notas_copia[0] = 200
    print(f"\n5. Modificando notas_copia[0] = 200")
    print(f"   Lista original: {notas}")
    print(f"   Lista copia: {notas_copia}")
    print("   → Solo la copia cambia, el original permanece igual!")
# Función para modificar notas interactivamente
def modificar_notas_interactivamente():
    """Permite al usuario modificar las notas de manera interactiva"""
    print("\n--- MODIFICACIÓN INTERACTIVA ---")
    
    # Crear lista inicial
    notas = [60, 70, 80, 90]
    notas_referencia = notas
    
    print(f"Lista inicial: {notas}")
    print(f"ID de memoria: {id(notas)}")
    # ID de la referencia
    while True:
        print(f"\nLista actual: {notas}")
        print("¿Qué deseas hacer?")
        print("1. Modificar una nota")
        print("2. Agregar una nota")
        print("3. Eliminar una nota")
        print("4. Volver al menú principal")
        # Pausa para continuar
        opcion = Teclado.read_integer("Selecciona una opción (1-4):", min_value=1, max_value=4)
        # Modificar nota
        if opcion == 1:
            if len(notas) == 0:
                print("No hay notas para modificar.")
                continue
                
            indice = Teclado.read_integer(
                f"Índice a modificar (0-{len(notas)-1}):", 
                min_value=0, 
                max_value=len(notas)-1
            )
            nueva_nota = Teclado.read_double(
                "Nueva nota:", 
                min_value=0, 
                max_value=100
            )
            notas[indice] = nueva_nota
            print(f"Nota modificada. Lista: {notas}")
            print(f"ID sigue siendo el mismo: {id(notas) == id(notas_referencia)}")
        # Agregar nota
        elif opcion == 2:
            nueva_nota = Teclado.read_double(
                "Nueva nota a agregar:", 
                min_value=0, 
                max_value=100
            )
            notas.append(nueva_nota)
            print(f"Nota agregada. Lista: {notas}")
        # Eliminar nota
        elif opcion == 3:
            if len(notas) == 0:
                print("No hay notas para eliminar.")
                continue
                
            indice = Teclado.read_integer(
                f"Índice a eliminar (0-{len(notas)-1}):", 
                min_value=0, 
                max_value=len(notas)-1
            )
            nota_eliminada = notas.pop(indice)
            print(f"Nota {nota_eliminada} eliminada. Lista: {notas}")
        # Volver al menú principal
        elif opcion == 4:
            break
# Función para demostrar referencia vs copia
def demostrar_referencia_vs_copia():
    """Demuestra la diferencia entre referencias y copias"""
    print("\n--- REFERENCIA VS COPIA ---")
    
    # Lista original
    original = [10, 20, 30, 40]
    print(f"Lista original: {original}")
    print(f"ID original: {id(original)}")
    
    # Referencia (alias)
    referencia = original
    print(f"\nCreando referencia: referencia = original")
    print(f"ID referencia: {id(referencia)}")
    print(f"¿Son el mismo objeto? {original is referencia}")
    
    # Copia superficial
    copia_superficial = copy.copy(original)
    print(f"\nCreando copia superficial: copy.copy(original)")
    print(f"ID copia superficial: {id(copia_superficial)}")
    print(f"¿Son el mismo objeto? {original is copia_superficial}")
    
    # Copia profunda
    copia_profunda = copy.deepcopy(original)
    print(f"\nCreando copia profunda: copy.deepcopy(original)")
    print(f"ID copia profunda: {id(copia_profunda)}")
    print(f"¿Son el mismo objeto? {original is copia_profunda}")
    
    # Modificar cada una
    print(f"\n--- MODIFICANDO CADA LISTA ---")
    referencia[0] = 999
    copia_superficial[1] = 888
    copia_profunda[2] = 777
    
    print(f"Después de modificar:")
    print(f"Original:         {original}")
    print(f"Referencia:       {referencia}")
    print(f"Copia superficial: {copia_superficial}")
    print(f"Copia profunda:   {copia_profunda}")
    
    print(f"\nObservación:")
    print(f"- Original y referencia son iguales: {original == referencia}")
    print(f"- Original y copia superficial son diferentes: {original != copia_superficial}")
    print(f"- Original y copia profunda son diferentes: {original != copia_profunda}")
# Comparar IDs de memoria
def comparar_ids():
    """Compara IDs de diferentes tipos de objetos"""
    print("\n--- COMPARACIÓN DE IDs ---")
    
    # Objetos inmutables
    print("OBJETOS INMUTABLES:")
    a = 42
    b = 42
    print(f"a = 42, ID: {id(a)}")
    print(f"b = 42, ID: {id(b)}")
    print(f"¿Mismo objeto? {a is b}")
    
    a = 1000
    b = 1000
    print(f"\na = 1000, ID: {id(a)}")
    print(f"b = 1000, ID: {id(b)}")
    print(f"¿Mismo objeto? {a is b}")
    print("(Números grandes pueden tener IDs diferentes)")
    
    # Objetos mutables
    print(f"\nOBJETOS MUTABLES:")
    lista1 = [1, 2, 3]
    lista2 = [1, 2, 3]
    print(f"lista1 = [1, 2, 3], ID: {id(lista1)}")
    print(f"lista2 = [1, 2, 3], ID: {id(lista2)}")
    print(f"¿Mismo objeto? {lista1 is lista2}")
    print(f"¿Mismo contenido? {lista1 == lista2}")
# Función principal
def main():
    """Función principal del programa"""
    print("Bienvenido al ejercicio de Referencias a Memoria en Python")
    print("Este programa demuestra cómo Python maneja las referencias a objetos.")
    
    while True:
        mostrar_menu()
        opcion = Teclado.read_integer("Selecciona una opción (1-5):", min_value=1, max_value=5)
        # Ejecutar la opción seleccionada
        if opcion == 1:
            demostracion_basica()
        elif opcion == 2:
            modificar_notas_interactivamente()
        elif opcion == 3:
            demostrar_referencia_vs_copia()
        elif opcion == 4:
            comparar_ids()
        elif opcion == 5:
            print("\n¡Gracias por usar el programa!")
            print("Esperamos que hayas entendido mejor las referencias en Python.")
            break
        # Pausa para continuar
        input("\nPresiona Enter para continuar...")
# Punto de entrada del programa
if __name__ == "__main__":
    main()
