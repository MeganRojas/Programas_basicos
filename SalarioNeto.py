# Programa para calcular el salario neto
Salario_bruto = float(input("Salario bruto: "))
Porcentaje = float(input("% impuestos: "))
deducciones = float(input("deducciones: "))
impuesto = Salario_bruto * (Porcentaje / 100)
Salario_neto = Salario_bruto - impuesto - deducciones
print("El salario neto es: ", Salario_neto)
