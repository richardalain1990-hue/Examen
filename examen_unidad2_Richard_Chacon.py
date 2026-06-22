#Ingresar datos
ventas = int(input("¿Cuantas ventas quieres registrar?: "))
nombres = [None] * ventas
montos = [None] * ventas
for i in range(ventas):
    nombres[i] = (input("Ingrese el nombre del vendedor: "))
    montos[i] = float(input(f"Ingrese el monto: $ "))
    if montos[i] < 0:
        input("No valido, Ingrese una cantidad real: $")

#Encabezado de la tabla
print("=" * 65)
print(f"{"Vendedor":<10} {"Monto":<15} {"Comision %":<12} {"Comision $":<20}")
print("="*65)
#Variables para calcular el resumen
total_ventas = 0
total_comisiones = 0
max_cantidad = -1
#ciclo para asignar cada dato a cada nombre
for i, nombre in enumerate(nombres):
    monto = montos[i]
    if montos[i] >= 5000:
        porcentaje = 0.12
    elif montos[i] >= 2000:
        porcentaje = 0.08
    elif montos[i] >= 500:  
        porcentaje = 0.05
    else: 
        porcentaje = 0.03
    comision = montos[i] * porcentaje   #calculos de porcentajes
    comision_porcentaje = porcentaje
    comision_pesos = comision
    total_ventas = total_ventas + monto
    total_comisiones = total_comisiones + comision_pesos
    if monto > max_cantidad:
        max_cantidad = monto
        mejor_vendedor = nombres[i]

#asignacion de datos
    print(f"{nombre:<10} {monto:<15.2f} {comision_porcentaje:<12} {comision_pesos:<20.2f}")
print("=" * 65)
#salida final
print(f"El total de ventas fueron: {total_ventas:.2f}")
print(f"El total de comisiones fueron: {total_comisiones:.2f}")
print(f"Mejor vendedor del día: {mejor_vendedor} con ${max_cantidad:.2f}")