# generar_datos.py
import csv
import random
import sys

NOMBRES = ["Juan Carlos", "María Elena", "Pedro Luis", "Ana Lucía", "José Manuel", "Rosa", "Luis", "Carla", "Mario", "Elena", "Diego", "Patricia", "Andrés", "Lucía", "Carlos", "María", "Juan", "Ana", "Pedro", "Sofía", "Valeria", "Camila", "Jorge", "Gabriela", "Fernando", "Daniela", "Ricardo", "Carmen", "Alejandro", "Isabel", "Manuel", "Rosa María", "Miguel", "Laura", "Javier", "Paula", "Francisco", "Andrea", "Antonio", "Claudia"]
APELLIDOS = ["García Torres", "Quispe López", "Mendoza Rojas", "García Flores", "Sánchez Pérez", "Garay Díaz", "Garrido Salas", "Gutiérrez Ramos", "Fernández de Córdova", "Yupanqui Ríos", "Pérez Gómez", "Ramírez Castro", "Torres Vega", "Flores Ríos", "Rojas Luna", "Chávez Silva", "Vargas Mendoza", "Espinoza Huamán", "Huamán Quispe", "Ramos Condori", "Cáceres Villalobos", "Paredes Aguilar", "Zamora Delgado", "Ríos Paredes", "Guzmán Ccahuana", "Ttito Mamani", "Choque Apaza", "Flores Ccama", "Ccori Ticona", "Puma Chura", "Valdivia Salas", "Cárdenas Ponce", "Zúñiga Herrera", "Medina Rojas", "Palomino Cáceres", "Cruz Villanueva", "Rojas Tello", "Ruiz Paredes", "Salazar Ochoa", "Molina Vílchez", "Garrido Vargas", "Garay Huamán", "García Quispe", "Sánchez Torres", "Pérez Flores", "Mendoza Ríos", "Quispe Ccori", "Huamán Puma"]
CIUDADES = ["Cusco", "Lima", "Andahuaylas", "Abancay", "Arequipa", "Puno", "Trujillo", "Chiclayo", "Iquitos", "Huancayo", "Piura", "Tacna", "Ica", "Ayacucho", "Cajamarca", "Chimbote", "Juliaca", "Huaraz", "Tumbes", "Moquegua"]

def generar_csv(nombre_archivo, cantidad):
    print(f"Generando {nombre_archivo} con {cantidad} registros...")
    codigos = random.sample(range(100000, 100000 + (cantidad * 2)), cantidad)
    codigos.sort()
    with open(nombre_archivo, "w", newline="", encoding="utf-8") as f:
        escritor = csv.writer(f)
        escritor.writerow(["Codigo", "Nombres", "Apellidos", "Edad", "Ciudad", "Puntaje"])
        for codigo in codigos:
            escritor.writerow([
                codigo,
                random.choice(NOMBRES),
                random.choice(APELLIDOS),
                random.randint(18, 80),
                random.choice(CIUDADES),
                random.randint(0, 1000)
            ])
    print(f"✅ {nombre_archivo} creado.\n")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        cantidad = int(sys.argv[1])
        nombre = sys.argv[2] if len(sys.argv) > 2 else f"datos_{cantidad}.csv"
        generar_csv(nombre, cantidad)
    else:
        generar_csv("datos_1000.csv", 1000)
        generar_csv("datos_10000.csv", 10000)
        generar_csv("datos_100000.csv", 100000)
        generar_csv("datos_500000.csv", 500000)
        generar_csv("datos_500000.csv", 1000000)
        print("¡Escenarios generados! (Recuerda que el de 1M ya lo tienes como personas_1000000.csv)")