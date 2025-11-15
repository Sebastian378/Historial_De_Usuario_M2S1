#Aca usamos una funcion llamada "agregarProducto" para pedir los datos del producto que queremos agregar
def agregarProducto(inventario):
  print("-----Agregar Nuevos Productos-----")
  #asignamos a cada variable un input para guardar el dato que nos de el usuario sobre el producto
  nombreProducto = input("Escribe el producto que deseas agregar: ")
  precioProducto = input("Escribe el precio del producto: ")
  cantidadProductos = input("Escribe la cantidad del producto: ")
  #Creamos un diccionario con los datos del producto
  producto = {
    "nombre": nombreProducto,
    "precio": precioProducto,
    "cantidad": cantidadProductos
  }
  #Aca le indicamos al programa que cada que se agregue un producto nuevo lo agregue al final de la lista de inventario con .append de esta manera queda guardado el porducto en la lista inventario
  inventario.append(producto)
  print("Se agrego correctamente")



#Aca llamamos otra funcion llamada "mostrarInventario" con el parametro "inventario" para mostrar en pantalla todos los productos que se han agregado
def mostrarInventario(inventario):
  print("-----Lista de inventario-----")
  #Aca usamos el operador logico "not" para verificar si la lista "inventario" esta vacía, si la condicion es verdadera entonces se imprimira "Inventario Vacío"
  if not inventario:
    print("Inventario Vacío.")
  #Si la condicion anterior no se cumple se ejecuta la siguiente condicion, dentro de esta condicion usamos el bucle for para leer cada elemento guardado dentro de la lista "inventario"
  else:
    for producto in inventario:
      print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")



#Usamos otra funcion llamada "calcularEstadisticas" con el parametro "inventario" para empezar a calcular las estadisticas del inventario
def calcularEstadisticas(inventario):
  #Creamos 2 variables que almacenan el 0 que acumulan resultados mientras se recorren los productos del inventario
  valorTotal = 0
  cantidadTotal = 0 
  #Creamos un bucle for que recorre cada elemento de la lista"inventario"
  for producto in inventario:
    try:
      #Convertimos "precio" y "cantidad" en numeros ya que estaban representadas como un string
      precio = float(producto['precio'])
      cantidad = int(producto['cantidad'])
    except ValueError:
      print(f"ERROR: El precio o cantidad de '{producto['nombre']}' no es un número válido.")
      continue
    #a la variable "valorProducto" le asignamos el valor de precio multiplicado por cantidad
    valorProducto = precio * cantidad
    valorTotal += valorProducto   # Suma el valor del producto actual al total acumulado
    cantidadTotal += cantidad #suma la cantidad actual al total acumulado
  #Salida de resultados
  print("REPORTE DE ESTADÍSTICAS:")
  # Usamos el formato :,.2f para mostrarlo como dinero con 2 decimales
  print(f"Valor Total del Inventario: ${valorTotal:,.2f}")
  print(f"Cantidad Total de Productos Registrados: {cantidadTotal}")



#Creamos una lista vacia llamada inventario
inventario = []
#Creamos una señal que indica que el programa esta corriendo con un dato booleano 
ejecutando = True
#Creamos un bucle
#Mientras "Ejecutando" sea (True) sigue ejecutando lo que esta dentro del bucle
while ejecutando:
  #Mostramos el menu principal lo imprimimos con "print("")"
  print("-----Menú principal------")
  print("1. Agregar Productos")
  print("2. Mostrar Inventario")
  print("3. Calcular Estadisticas")
  print("4. Salir")  
  #Creamos una variable llamada "opcion" para guardar la respuesta del usuario sin importar cual elija
  opcion = input("Ingresa la opcion que deseas ejecutar (1-4):").strip()
  #Aca le decimos al programa que si la variable opcion es num.1 entonces que imprima el paso correspondiente
  if opcion == '1':
  #Si la condicion anterior se cumple entonces imprime:
    agregarProducto(inventario)
  #Si la primera condicion es falsa entonces pasamos a ejecutar la siguiente
  #Aca decimos que si a la variable "opcion" le dan el valor num.4 entonces finaliza el programa
  elif opcion == '4':
  #Aca cambiamos el valor de la variable "ejecutando" a false para detener el programa
    ejecutando = False
    print("Programa Finalizado")
  #Aca decimos si no es ninguna de las 2 condicionales anteriores entonces ejecutar la opcion 2 que seria mostrar el inventario
  elif opcion == '2':
    mostrarInventario(inventario)
  #Aca decimos si no es ninguna de las 2 condicionales anteriores entonces ejecutar la opcion 3 que seria calcular las estadisticas
  elif opcion == '3':
    calcularEstadisticas(inventario)
  #Si el usuario no pone ninguna de las 4 opciones entonces ponemos un else para que no salga error en el programa
  else:
    print("Opcion incorrecta, Por favor digita una opcion del 1-4.")

