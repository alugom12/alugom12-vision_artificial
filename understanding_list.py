names = []
print(names)

#Metodo append para agregar elementos al dinal de la lista
names.append("Charly")
names.append("Mar")
names.append("Alexis")
names.append("Erick")
names.append("Jona")
names.append("Arce")

print(names)
print(type(names))
print(len(names))

#Metodo insert para agregar elementos en una posicion deseada
names.insert(1, "hector")
print(names)

#Metodo pop() sin indice para eliminar el ultimo elemento de la lista
names.pop()
print(names)

#Metodo pop() con indice para elimnar un elemento deseado
names.pop(2)
print(names)

#Metodo remove(val) para eliminar elementos poor valor
names.remove("Charly")
print(names)