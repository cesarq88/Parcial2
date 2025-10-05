 def pares_lista(lista):
     nueva_lista=[ ]

           for i in lista : 
               if  i% 2 == 0: 
               nueva_lista.append(i)
          return nueva_lista
#-------------------------------------------------------------------------------------------

class Pila(): 
    def __init__(self):
        self.lista = []
        
    def esta_vacia(self):
        return len(self.lista) == 0  
     
    def apilar(self, elemento):
        self.lista.append(elemento)

    def desapilar(self):
        if not self.esta_vacia(): 
            return self.lista.pop()
class Cola :

    def __init__(self):
        self.lista  = []
    def esta_vacia(self):
        return len(self.lista) == 0

    def encolar(self, elemento):
        self.lista.append(elemento)

    def desencolar(self):
        if not self.esta_vacia():
            return self.lista.pop(0)
#---------------------------------------------------------------------------------------
def invertir_lista(lista):
   pila = Pila() 
   for elemento in lista :
       pila.apilar(elemento)
   lista_invertida = []
   while not pila.esta_vacia():
       lista_invertida.append(pila.desapilar())
   return lista_invertida
#----------------------------------------------------------------------------------------------------
def verificar_simmetria(cadena_caracteres):
    pila = Pila()
    Par_corc_llave = {')':'(', '}':'{', ']':'['}#creamos un diccionario con los pares de corchetes, paranteis y llaves 
    for caracter in cadena_caracteres: #recorremos la cadena suministrada para ver si esta balanceada
        if caracter in Par_corc_llave.values(): # aca vemos si el caracter es uno de apertura , o valor 
            pila.apilar(caracter)# lo apilamos 
        elif caracter in Par_corc_llave.keys(): # pero si es un simbolo para cerrar o una keys para dicccionario 
            if pila.esta_vacia() or pila.desapilar() != Par_corc_llave[caracter]:#si la pila esta vacia no tenemos nada que cerrar entoces invalido , si cuando desapila y toma el ultimo 
                                                                                 # que entro y no concide con el caracter evaluado entocnes retorna falso
                return False 
    return pila.esta_vacia()#al final verificamos si la pila quedo vacia, y devuelve true , osea esta balanceada o si quedo algo sin cerrar devuelve  falso  
        
print(verificar_simmetria("{[()]}"))   
print(verificar_simmetria("{[(])}"))  