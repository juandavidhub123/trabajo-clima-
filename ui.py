"""
ui.py
------
Aquí vive toda la interfaz gráfica de la app (botones, textos, lista
en pantalla) osea la logica, construida con la librería Flet.

Este archivo también contiene el CRUD (Crear, Leer, Actualizar,
Borrar) de nuestra lista de "ciudades favoritas".

Este archivo no sabe CÓMO se consulta el clima por internet: eso
se lo pide a api.py. y api lo consulta en la pagina 
"""

import flet as ft
# "ft" es simplemente el apodo (alias) que le damos a la librería
# flet para no tener que escribir "flet" completo todo el tiempo.

import api
# Importamos nuestro propio archivo api.py para poder usar su
# función obtener_clima().


def main(page: ft.Page):
    """
    Función principal de la interfaz. Flet la llama automáticamente
    y le entrega "page", que representa la pantalla de la app.
    Aquí armamos todos los elementos visuales y la lógica del CRUD.
    """

    # -----------------------------------------------------------
    # CONFIGURACIÓN BÁSICA DE LA PANTALLA
    # -----------------------------------------------------------
    page.title = "Mis Ciudades del Clima"
    page.scroll = ft.ScrollMode.AUTO
    page.padding = 20

    # -----------------------------------------------------------
    # "BASE DE DATOS" EN MEMORIA
    # -----------------------------------------------------------
    # Esta lista es donde guardamos las ciudades favoritas mientras
    # la app está abierta. Cada elemento es un diccionario como:
    # {"ciudad": "Medellin", "temperatura": 24, "descripcion": "..."}
    ciudades_favoritas = []

    # -----------------------------------------------------------
    # CONTROLES DE LA PANTALLA (elementos visuales) 
    # -----------------------------------------------------------

    # Campo de texto donde el usuario escribe el nombre de la ciudad.
    campo_ciudad = ft.TextField(label="Nombre de la ciudad", width=250)

    # ft.Column es un contenedor que va poniendo elementos uno debajo
    # de otro. Aquí es donde vamos a "dibujar" la lista de ciudades
    # cada vez que algo cambie (agregar, editar o eliminar).
    lista_ciudades = ft.Column()

    # -----------------------------------------------------------
    # FUNCIONES DEL CRUD
    # -----------------------------------------------------------

    def mostrar_mensaje(texto):
        """Muestra un mensaje corto abajo de la pantalla"""
        page.snack_bar = ft.SnackBar(content=ft.Text(texto))
        page.snack_bar.open = True
        page.update()

    def actualizar_lista():
        """
        READ (Leer): vuelve a mostrar en pantalla toda la lista de
        ciudades_favoritas. La llamamos cada vez que la lista cambia
        (después de crear, editar o eliminar) para que se vea
        reflejado el cambio de inmediato.
        """
        lista_ciudades.controls.clear()

        if not ciudades_favoritas:
            lista_ciudades.controls.append(
                ft.Text("No has agregado ninguna ciudad todavía.")
            )

        # enumerate nos da, además de cada ciudad, su posición (índice)
        # dentro de la lista. Necesitamos ese índice para saber cuál
        # ciudad editar o eliminar cuando el usuario haga clic.
        for indice, ciudad_info in enumerate(ciudades_favoritas):
            fila = ft.Row(
                controls=[
                    ft.Text(
                        f"{ciudad_info['ciudad']}: "
                        f"{ciudad_info['temperatura']}°C, "
                        f"{ciudad_info['descripcion']}",
                        width=280,
                    ),
                    ft.IconButton(
                        icon=ft.Icons.REFRESH,
                        tooltip="Actualizar clima",
                        on_click=lambda e, i=indice: actualizar_ciudad(i),
                    ),
                    ft.IconButton(
                        icon=ft.Icons.DELETE,
                        tooltip="Eliminar",
                        on_click=lambda e, i=indice: eliminar_ciudad(i),
                        ),
                ]
            )
            lista_ciudades.controls.append(fila)

        page.update()

    def agregar_ciudad(e):
        """
        CREATE (Crear): toma el nombre escrito en el campo de texto,
        consulta su clima en la API y, si existe, la agrega a la
        lista de favoritas.
        """
        nombre_ciudad = campo_ciudad.value.strip()

        if not nombre_ciudad:
            mostrar_mensaje("Escribe el nombre de una ciudad primero.")
            return

        # Aquí consumimos la API (primer consumo: al crear).
        datos_clima = api.obtener_clima(nombre_ciudad)

        if datos_clima is None:
            mostrar_mensaje("No se encontró esa ciudad. Revisa el nombre.")
            return

        ciudades_favoritas.append(datos_clima)
        campo_ciudad.value = ""  # limpiamos el campo de texto cada vez que buscamos
        actualizar_lista()

    def actualizar_ciudad(indice):
        """
        UPDATE (Actualizar): vuelve a consultar el clima de una
        ciudad que ya estaba guardada (por si la temperatura cambió)
        y reemplaza sus datos viejos por los nuevos.
        """
        nombre_ciudad = ciudades_favoritas[indice]["ciudad"]

        # Aquí consumimos la API otra vez (segundo consumo: al actualizar).
        datos_nuevos = api.obtener_clima(nombre_ciudad)

        if datos_nuevos is None:
            mostrar_mensaje("No se pudo actualizar el clima de esa ciudad.")
            return

        ciudades_favoritas[indice] = datos_nuevos
        actualizar_lista()

    def eliminar_ciudad(indice):
        """
        DELETE (Eliminar): quita de la lista la ciudad que está en
        la posición "indice".
        """
        ciudades_favoritas.pop(indice)
        actualizar_lista()

    # -----------------------------------------------------------
    # BOTÓN PARA AGREGAR (dispara la función agregar_ciudad)
    # -----------------------------------------------------------
    boton_agregar = ft.ElevatedButton(
        "Agregar ciudad",
        icon=ft.Icons.ADD,
        on_click=agregar_ciudad,
    )

    # -----------------------------------------------------------
    # ARMAMOS TODA LA PANTALLA
    # -----------------------------------------------------------
    page.add(
        ft.Text("Mis Ciudades del Clima", size=24, weight=ft.FontWeight.BOLD),
        ft.Row(controls=[campo_ciudad, boton_agregar]),
        ft.Divider(),
        lista_ciudades,
    )

    # Mostramos la lista vacía (o lo que haya) apenas se abre la app.
    actualizar_lista()