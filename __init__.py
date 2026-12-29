# coding: utf-8
"""
Base para desarrollo de modulos externos.
Para obtener el modulo/Funcion que se esta llamando:
     GetParams("module")

Para obtener las variables enviadas desde formulario/comando Rocketbot:
    var = GetParams(variable)
    Las "variable" se define en forms del archivo package.json

Para modificar la variable de Rocketbot:
    SetVar(Variable_Rocketbot, "dato")

Para obtener una variable de Rocketbot:
    var = GetVar(Variable_Rocketbot)

Para obtener la Opcion seleccionada:
    opcion = GetParams("option")


Para instalar librerias se debe ingresar por terminal a la carpeta "libs"

    pip install <package> -t .

"""
import requests
import os
import sys

base_path = tmp_global_obj["basepath"]
cur_path = base_path + 'modules' + os.sep + 'labsmobile' + os.sep + 'libs' + os.sep
sys.path.append(cur_path)
import xmltodict
import json


"""
    Obtengo el modulo que fueron invocados
"""



DEFAULT_CONNECT_TIMEOUT = 30  # segundos para establecer la conexión
DEFAULT_READ_TIMEOUT = 60     # segundos para esperar la respuesta


def to_seconds(value, default):
    import math
    if value in (None, ""):
        return default
    
    try:
        value = float(value)
    except (ValueError):
        raise Exception("The timeout must be a number of seconds.")
    
    if not math.isfinite(value) or value <= 0:
        raise Exception("The timeout must be a positive number of seconds.")
    return value


def request(method, url, timeout, **kwargs):
    import requests
    try:
        return requests.request(method, url, timeout=timeout, **kwargs)
    except requests.exceptions.ConnectTimeout:
        raise Exception(f"Could not connect to labsmobile within {timeout[0]:g} seconds.")
    except requests.exceptions.ReadTimeout:
        raise Exception(f"labsmobile did not respond within {timeout[1]:g} seconds.")
    except requests.exceptions.ConnectionError as e :
        raise Exception(f"Connection error with labsmobile: {e}") from e
    
    
module = GetParams("module")

if module == "sendsms":

    username = GetParams('username')
    password = GetParams('password')
    number_ = GetParams('number_')
    sender = GetParams('sender')
    message_ = GetParams('message_')
    timeout=  (DEFAULT_CONNECT_TIMEOUT, to_seconds(GetParams('timeout'), DEFAULT_READ_TIMEOUT))
    var_ = GetParams('var_')

    try:

        
        res = request("get", "http://api.labsmobile.com/get/send.php?username="+username+"&password="+password+"&msisdn="+number_+"&sender=SENDER&message="+message_+"", timeout=timeout)
        #print('RES1',res.content)


        res = res.text

        code = json.dumps(xmltodict.parse(res))
        code = eval(code)
        code = code['response']
        code.pop('subid')

        SetVar(var_,code)

    except Exception as e:
        PrintException()
        raise e


