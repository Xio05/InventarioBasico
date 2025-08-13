#crearemos un CRUD , que es una rutina basica para todos sistema 
#compuitacional
#significa Create(insertar) Read(Leer) Update(modificar) Delete(eliminar)
#son las acciones que se realizan con cualquier entidad de una base de datos 
import os#para funciones del sistema operativo
import time 
import mysql.connector#es una libreria externa hay que istalarla
#crearemos el modulo que conectara pyton con labase de datos
mybd=mysql.connector.connect(
    host='localhost',#conectamos al equipo local
    user='root',#nos conectamos con el usuario root
    password='mysql',#si contrase;a
    database='farmaciaperu'#nombre de la base de datos a manipular
)
#crearemos un cursor(un objeto para ejecutar comandos en la base de datos)
mycursor = mybd.cursor()

#crearemos un manu que cera el usuario,(nuestro peque;o front end)
while True:
    print('-----Menu del sistema'
          '\n1,Insertar un producto'
          '\n2. eliminar un producto'
          '\n3. Buscar un producto'
          '\n4. Modificar un producto'
          '\n5. Mostrar el catalogo del productos'
          '\n6. Salir del Sistema')
    opcion=int(input('Elige una opcion del Menu:   '))
    #si el usuario elige la opcion 1
    if  opcion==1:#el usuario quiere guardar un nuevo producto(Create)
        clave=input('Clave del producto:   ')
        nombre=input('Nombre del producto:   ')
        precio=float(input('Precio del producto:   '))
        #creamos la istruc=ion sql para insertar
        sql='INSERT INTO productos(clave, nombre, precio) VALUES (%s, %s, %s)'

        #creamos la tupla para insertar datos
        val=(clave,nombre,precio)
        #preparamos para insertar
        mycursor.execute(sql,val)
        #intersectamos
        mybd.commit()
        #avisamos al usuario
        print('Productp agregado al sistema....')
        time.sleep(1)
        os.system('cls')#en mac o linux se pone crearl
    elif opcion==2:#eliminar un producto(delete)

        clave=input('Ingresa la clave del producto a eliminar:   ')
        #creamos la istrucion sql para elimnar
        sql='DELETE FROM productos WHERE clave=%s'
        #creamos la tupla 
        val=(clave,)
        #usamos el cursor para ejecutar la isntruccion
        mycursor.execute(sql,val)
        #realizamos la modificaciopn
        mybd.commit()
        #avisamos al usuario
        print(mycursor.rowcount,'Productos eliminados')
        time.sleep(2)
        os.system('cls')
    elif opcion==3:#Buscar producto(REad)
        clave=input('Escribe la clave del producto a buscar')
        #creamos la consulta de busqueda 
        sql='SELECT * FROM productos  WHERE CLAVE=%s'
        #CREAMOS LA TUPLA
        val=(clave,)
        #preparamos la instrucion
        mycursor.execute(sql,val)
        #verificamos si existe el registro o el producto
        myresult=mycursor.fetchall()
        if myresult:
            print('El producto si exite en el sistema....')
        else:
            print('El producto no exiet en el sistema....')
        time.sleep(2)
        os.system('cls')
    elif opcion==4:#modificr los datos de un producto (Update)
        #pedimos los datos del productp a modificar
        clave=input('Clave del productp a modificar')
        nombre=input('Nuevo nombre del producto:  ')
        precio=input('Nuevo precio del producto:   ')
        #creamos la consulta de actualizacion
        sql='UPDATE productos SET nombre=%s,precio=%s WHERE clave=%s'
        #creamos la tupla con los nuevos datos
        val=(nombre,precio,clave)
        #usamos el curosr para la ejecucion
        mycursor.execute(sql,val)
        #se realiza la modificacion en la tabla 
        mybd.commit()
        #avisamos al usuario
        print('El producto se ha modificado correctamente....')
        time.sleep(2)
        os.system('cls')
    elif opcion==5:#Consulta general(Read)
        #creamos la consulta general de la tabla productos
        mycursor.execute('SELECT*FROM productos')
        myresult=mycursor.fetchall()
        #mostramos la informacion
        print('----CTALOGO DE PRODUCTOS---')
        for x in myresult:
            #imprimos en pantalla cada fila o registro de la tabla 
            print(x) 
        time.sleep(4)
        os.system('cls')
    elif opcion ==6:#salir del sistema
        respuesta=input('eSTAS SEGURO QUE QUIERES SALIR (S/N):  ')
        if respuesta.upper()=='S':
            print('Saliendo del sistema....')
            time.sleep(2)
            os.system('cls')
            break#se debe elijir para salir del menu
        else:
            time.sleep(2)
            os.system('cls')
    else:#si la opcion no es del 1 al 6 avisa lo siguente
        print('Esta opcion no se encuentra en el menu,intentalo de nuevo....')
        time.sleep(2)
        os.system('cls')
#cerrar la base de datos para que no se fragmente
mybd.close()


