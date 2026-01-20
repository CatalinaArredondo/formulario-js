import os 
os.system 

#objetivo: ingresar 3 numeros e imprimir el mayor en una segunda etapa validar que los numeros sean distintos 

print("Bienvenido")

num1=100
num2=5
num3=3


if  num1 == num2 == num3 or num1==num2 or num1==num3 or num2==num3:
    print ("todos los numeros deben ser distintos")
elif num1>num2 and num1>num3:
    print("num1 es mayor ")
elif num2>num3:
    print("num2, es mayor ")
else:
    print("c es mayor ")

