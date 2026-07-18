"""el archivo api se encarga de pedirle datos a un servicio de internet en este caso openweathermap
devolver la informacion en un diccionario de python, este es el archivo que consume el api REST """
import requests #request es una libreria que nos permite hacer peticiones a internet desde python 
API_KEY="d805c6ddd59641bef9daefe723c418ec" #api llave 
URL_BASE="https://api.openweathermap.org/data/2.5/weather" #direccion url de la pagina que nos da la pagina del clima en tiempo real

def obtener_clima(ciudad):
    """consultar el clima de la ciudad"""

    """parametro ciudad es el que busca la ciudad por nombre, y retorna un diccionario 
    con los datos del clima si todo salio bien y none sino existe o hubo algun problema"""
    #estos son los datos que la api necesita para saber que buscar 
    parametros = {
        "q": ciudad, 
        "appid": API_KEY, 
        "units": "metric", 
        "lang": "es",
    }
    #aqui es donde se consume la api y le hacemos peticion get "es parte del CRUD" a la url con los parametros de arriba
    respuesta= requests.get(URL_BASE, params=parametros)
    """si la respuesta no es 200 quiere decir que algo esta fallando """

    if respuesta.status_code != 200: 
        return None 
    #.json convierte la respuesta que viene en formato json en un diccionario de python que podamos usar
    datos = respuesta.json()
    
    # de todo lo que trae json solo nos muestre lo que necesitamos 
    clima = {
      "ciudad": datos["name"], 
      "temperatura": datos["main"]["temp"], 
      "descripcion": datos["weather"][0]["description"], 
    }

    return clima