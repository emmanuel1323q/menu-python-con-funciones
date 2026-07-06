lista=[]
def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar empleado")
    print("2. Buscar empleado")
    print("3. Eliminar empleado")
    print("4. Actualizar bonos")
    print("5. Mostrar empleados")
    print("6. Salir")
    print("=====================================")
def opciones():
    while True:
        try:
            opcion=int(input("igrese una opcion:"))
            return opcion
        except ValueError:
            print("ingrese los valores correctamente")
def menu():
    lista=[]
    while True:
        mostrar_menu()
        opcion=opciones()
        match opcion:
            case 1: 
                agregar_empleado(lista)
            case 2: 
                buscar_empleado(lista)
            case 3:
                eliminar_empleado(lista)

       

def validar_nombre(nombre):
    return nombre !=""
def validar_horas(horas):
    return horas >=0
def validar_sueldo(sueldo):
    return sueldo > 0.0

def agregar_empleado(lista):
    nombre=input("ingrese nombre del empleado").lower()
    horas_tabajadas=int(input("ingrese horas trabajadas en el mes"))
    sueldo_horas=float(input("ingrese pago por hora trabajada"))

    if not validar_nombre(nombre):
        print("tiene que ingresar un nombre")
        return
    if not validar_horas(horas_tabajadas):
        print("tiene que ingresar un valor mayor a 0")
        return
    if not validar_sueldo(sueldo_horas):
        print("debe ingresar un nomero mayor a 0.0")
        return
    trabajador={"nombre":nombre,
                "horas_trabajadas":horas_tabajadas,
                "sueldo_horas":sueldo_horas,
                "bono":False}
    lista.append(trabajador)
    print("trabajador guardado correctamente")

#2
def validar_buscar(lista,nombre):
    for i in range (len(lista)):
        if lista[i]["nombre"]==nombre:
            return i
    return -1
def buscar_empleado(lista):
    nombre=input("ingre empleadoa buscar").lower()
    indice= validar_buscar(lista,nombre)
    if indice==-1:
        print("no encontrado")
        return
    empleado=lista[indice]
    print(f"encontrado pocision{indice}")
    print(f"{empleado['nombre']} horas{empleado['horas_trabajadas']} sueldo:{empleado['sueldo_horas']}")

#3
def eliminar_empleado(lista):
    nombre=input("ingrese empleado a eliminar").lower()
    eliminar=validar_buscar(lista,nombre)
    if eliminar == -1:
        print(f"nomnre {nombre} no encontrado")
        return
    del lista[eliminar]
    print(f"{nombre} eliminado")
#4
def actualizar_bono(lista):
    for i in lista:
        if i ['horas_trabajadas']==160:
            i['bono']= True
        else:
            i['bono']=False
#5
def mostrar_empleado(lista):
    actualizar_bono(lista)
    print("=== LISTA DE EMPLEADOS ===")
    for i in lista:
        if i ['bono']== True:
            estado="CON BOBO"
        else:
            estado="SIN BONO"
       
        print(f"")
        print(f"")
        print(f"")
        print(f"")














menu()
