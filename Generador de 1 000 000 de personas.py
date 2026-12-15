import csv
import random
import time

OUTPUT_FILE = "personas_1000000.csv"
TOTAL_REGISTROS = 1_000_000
CODIGO_INICIAL = 100001
BATCH_SIZE = 50_000

NOMBRES_1 = [
    "Juan", "María", "Pedro", "Ana", "José", "Luis", "Carlos", "Elena",
    "Lucía", "Manuel", "Sofía", "Diego", "Valeria", "Jorge", "Camila", "Andrés"
]

NOMBRES_2 = [
    "Carlos", "Elena", "Luis", "Lucía", "Manuel", "Andrés", "Isabel", "Gabriel",
    "Fernanda", "Alberto", "Paola", "Ricardo", "Daniela", "Miguel", "Beatriz", "Raúl"
]

APELLIDOS = [
    "García", "Quispe", "Mendoza", "Sánchez", "Torres", "López", "Rojas", "Flores",
    "Pérez", "Huamán", "Mamani", "Castro", "Vargas", "Chávez", "Ramos", "Espinoza",
    "Gutiérrez", "Morales", "Silva", "Cruz"
]

CIUDADES = [
    "Cusco", "Lima", "Andahuaylas", "Abancay", "Arequipa",
    "Puno", "Tacna", "Trujillo", "Chiclayo", "Piura", "Huancayo", "Ayacucho"
]


def generar_csv(ruta_archivo: str = OUTPUT_FILE, cantidad: int = TOTAL_REGISTROS) -> None:
    inicio = time.time()

    # Códigos únicos correlativos (evita duplicados y colisiones de aleatoriedad)
    codigos = range(CODIGO_INICIAL, CODIGO_INICIAL + cantidad)

    rng = random.Random(42)
    choice = rng.choice
    randint = rng.randint

    with open(ruta_archivo, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=",")
        writer.writerow(["Código", "Nombres", "Apellidos", "Edad", "Ciudad", "Puntaje"])

        lote = []
        for idx, codigo in enumerate(codigos, start=1):
            # Aproximadamente 70% con dos nombres y 30% con un solo nombre
            if rng.random() < 0.7:
                n2 = choice(NOMBRES_2)
                n1 = choice([n for n in NOMBRES_1 if n != n2])
                nombres = f"{n1} {n2}"
            else:
                nombres = choice(NOMBRES_1)

            ap1 = choice(APELLIDOS)
            ap2 = choice(APELLIDOS)
            apellidos = f"{ap1} {ap2}"

            edad = randint(18, 80)
            ciudad = choice(CIUDADES)
            puntaje = randint(0, 1000)

            lote.append([codigo, nombres, apellidos, edad, ciudad, puntaje])

            if len(lote) >= BATCH_SIZE:
                writer.writerows(lote)
                lote.clear()

        if lote:
            writer.writerows(lote)

    duracion = time.time() - inicio
    print(f"Listo: {cantidad:,} registros guardados en '{ruta_archivo}' en {duracion:.2f} s.")


if __name__ == "__main__":
    generar_csv()