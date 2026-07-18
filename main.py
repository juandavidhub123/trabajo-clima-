"""main.py es el punto de entrada de la aplicacion o el punto de arranque del programa
es el que le dice al framework flet usa la funcion "main" desde UI para presentar la logica en la pantalla"""
import flet as ft # ft simplemente es un apodo que se le puso a la libreria para no tener que escribir el nombre completo cada vez que lo utilizamos
from ui import main #estamos trayendo desde el archivo UI la funcion main 

#ft.app abre la ventana de la aplicacion y llama la funcion main 
#que es la que trajimos de UI.py para que enseñe todo el contenido 

ft.app(target=main)
"""para ingresar a la terminal Ctrl+ ñ 
y para arrancar la aplicacion en gitbash colocar el comando python main.py """