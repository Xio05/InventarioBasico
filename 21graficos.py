#creamos otra interfaz grafica con tknter
import tkinter as tk
from tkinter import messagebox
#veremos el uso de etiquetas (como un print)
# y cuadors de texto(como un input)
def etiqueta_y_texto():#definimos el metodo
    ventana=tk.Tk()#invoco al metodo que crea ala ventana
    ventana.title('etiquetas y cuadro de texto')
    ventana.geometry('400x100+500+150')
    #usaremos la etiqueta label para mostrar texto en la ventana
    etiqueta=tk.Label(ventana,text='Escribe tu nombre=  ')
    etiqueta.pack()
    #entry:caja de texto que permite que el usuario escriba informacion
    entrada=tk.Entry(ventana)
    entrada.pack()
    #Button ejecutara una accion cuando el usuario haga clic
    boton=tk.Button(ventana,text='Mostrar',
                     command=lambda:messagebox.showinfo('Nombre',
                                                        f'Tu nombre es: {entrada.get()}'))
    boton.pack()
    ventana.mainloop()#muestra la ventana mientras el usuario no la cierre
#llamamos al metodo para que se ejecute
etiqueta_y_texto()