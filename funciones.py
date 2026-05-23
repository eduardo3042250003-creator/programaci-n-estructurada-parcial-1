import os; os.system("cls")
"""
  Una función es un conjunto de instrucciones agrupadas bajo un nombre en particular como un programa mas pequeño que cumple una funcion especifica. La funcion se puede reutulizar con el simple hecho de invocarla es decir mandarla llamar 

  Sintaxis:

   def nombredeMifuncion(parametros):
      bloque o conjunto de instrucciones

   nombredeMifuncion(parametros)

   Las funciones pueden ser de 4 tipos
  
    Funciones de tipo "Procedimiento" 
   1.- Funcion que no recibe parametros y no regresa valor
   3.- Funcion que recibe parametros y no regresa valor
    
    Funciones de tipo "Funcion"
   2.- Funcion que no recibe parametros y regresa valor
   4.- Funcion que recibe parametros y regresa valor

"""
#1.- Funcion que no recibe parametros y no regresa valor
def funcion1 ():
   nombre=input("nombre: ").strip().upper()
   apellidos=input("apellidos: ").strip().upper()
   print(f"nombre del alumno es: {nombre} {apellidos}")
 #3.- Funcion que recibe parametros y no regresa valor 
def funcion2 (nom,ape):
   apellidos=ape
   print(f"nombre del alumno es: {nom} {apellidos}")
def funcion3 ():
   nombre = input ("nombre: ")
   apellido = input("apellido: ")
   nombre_c= str(f"{nombre} {apellido}")
   return nombre_c
 #4.- Funcion que recibe parametros y regresa valor
def funcion4 (nom,ape):
   nombre_c= str(f"{nom} {ape}")
   return nombre_c

#Invocar las funciones
funcion1()
nombre1=input("nombre: ").strip().upper()
apellidos1=input("apellidos: ").strip().upper()
funcion2(nombre1,apellidos1)
nombre_alumno=funcion3()
nombre2=input("nombre: ").strip().upper()
apellidos2=input("apellidos: ").strip().upper()

nombre_alumno2=funcion4(nombre2,apellidos2)

