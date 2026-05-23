import os; os.system("cls")
a=0
c=0
resp=True
while resp  == True:  
    nombre=input("nombre: ")
    horas_trab=int(input("horas trabajasdas: "))
    sueldo_hora=float (input("sueldo por hora: "))
    aumento=0
    sueldo=sueldo_hora*horas_trab
    if horas_trab== 10:
        aumento=sueldo*.20
    elif horas_trab ==15:
        aumento=sueldo*.30
    elif horas_trab==20:
        aumento=sueldo*.15
    elif horas_trab > 25:
        aumento=sueldo*.08
    else: aumento=0
    sueldo_neto=sueldo+aumento
    print (f"el sueldo es de ${sueldo} con un aumento de ${aumento}")
    print(f"sueldo neto: ${sueldo_neto}")
    c+=1
    a=a+sueldo_neto
    print("\n")
    respuesta=input(f"\tdeseas agregar otro trabajador:... ").strip().upper()
    while respuesta != "SI" and respuesta != "NO":
        respuesta=input(f"\tdeseas agregar otro trabajador:... ").strip().upper()
    if respuesta =="NO":
        resp=False
os.system("cls")
print (f"numero de trabajadores ingresados: {c} \ntotal de sueldos ingresados ${a}" )
   