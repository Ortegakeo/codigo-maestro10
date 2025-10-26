# -*- coding: utf-8 -*-

import tkinter as tk
from tkinter import messagebox, font, Scrollbar, Text, Frame

# ============================================================
# CODEFORGE BIOMÉDICO MASTER STUDY
# Autor: ñauñauñau 
#
# OBJETIVO:
#  - Tener un banco gigante de códigos clínicos/matemáticos
#    exactamente en el estilo que les piden en evaluaciones.
#  - Cada código ya viene con:
#      * manejo de error try/except
#      * comentarios claros
#      * variables entendibles
#      * loops simples
#  - Todo offline, sin librerías externas raras.
#
# CATEGORÍAS:
#   Glucosa
#   IMC / Riesgo metabólico
#   Presión arterial
#   Frecuencia cardíaca
#   HOMA-IR
#   EVA / Dolor
#   ADN / Genómica
#   Pacientes y Camas UCI
#   Mini Base de Datos de Enfermedades
#   Herramientas base (listas, for, while, try/except)
#
# NIVELES:
#   Básico     -> 1 solo cálculo / clasificación
#   Normal     -> promedio / conteos básicos
#   Medio      -> porcentajes, tabulación, alerta riesgo
#   Complejo   -> lógica clínica tipo ficha hospital real
#
# INTERFAZ:
#   - Izquierda: botones de (Tema - Nivel)
#   - Derecha arriba: explicación humana tipo compañero
#   - Derecha abajo: código completo listo para copiar
#
# BOTÓN copiar: copia el código al portapapeles
#
# ============================================================

LESSONS = {
        "Legendario - Exportar Todo": {
        "explain": (
            "Calcula IMC, PAM, HOMA-IR y PaO2/FiO2.\n"
            "Guarda un CSV y un JSON con todos los datos.\n"
            "Ideal para pruebas integrales."
        ),
        "code": """\
import csv, json

def clasif_imc(imc):
    if imc<18.5: return "Bajo peso"
    elif imc<25: return "Normal"
    elif imc<30: return "Sobrepeso"
    else: return "Obesidad"

try:
    datos = []
    n = int(input("Pacientes: "))
    with open("resumen_total.csv","w",newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre","IMC","PAM","HOMA-IR","PaO2/FiO2","Riesgo"])
        for i in range(n):
            nom = input("Nombre: ")
            peso = float(input("Peso: "))
            talla = float(input("Talla: "))
            pas = float(input("PAS: "))
            pad = float(input("PAD: "))
            glu = float(input("Glucosa: "))
            ins = float(input("Insulina: "))
            pao2 = float(input("PaO2: "))
            fio2 = float(input("FiO2: "))

            imc = peso/(talla**2)
            pam = (pas + 2*pad)/3
            homa = (glu*ins)/405
            pafi = pao2/fio2 if fio2!=0 else 0
            riesgo = "ALTO" if (homa>4 or imc>30 or pafi<200) else "OK"

            writer.writerow([nom,round(imc,1),round(pam,1),round(homa,2),round(pafi,1),riesgo])
            datos.append({"nombre":nom,"IMC":imc,"PAM":pam,"HOMA":homa,"PaFi":pafi,"riesgo":riesgo})

    with open("resumen_total.json","w") as jf:
        json.dump(datos,jf,indent=4)
    print("Exportación completa: CSV + JSON.")
except:
    print("Error exportando datos clínicos.")
"""
    },

# ========================================================
# TABLAS CLÍNICAS Y FORMATOS
# ========================================================

"Tabla Formato Clínico": {
    "explain": (
        "Imprime tabla clínica tipo hoja de enfermería.\n"
        "Usa formato fijo por columnas."
    ),
    "code": """\
try:
    print(f"{'PACIENTE':<12}{'PAM':<10}{'IMC':<10}{'OXIG':<10}{'RIESGO':<10}")
    print("-"*52)
    for i in range(3):
        nombre = input("Nombre: ")
        pas = float(input("PAS: "))
        pad = float(input("PAD: "))
        pam = (pas + 2*pad)/3
        peso = float(input("Peso: "))
        talla = float(input("Talla: "))
        imc = peso/(talla**2)
        pao2 = float(input("PaO2: "))
        fio2 = float(input("FiO2: "))
        oxi = pao2/fio2 if fio2!=0 else 0
        riesgo = "ALTO" if oxi<200 or imc>30 else "OK"
        print(f"{nombre:<12}{round(pam,1):<10}{round(imc,1):<10}{round(oxi,1):<10}{riesgo:<10}")
except:
    print("Error al generar tabla clínica.")
"""
},

    # ========================================================
    # JSON Y CSV — EXPORTAR INFORMES
    # ========================================================

    "JSON - Ficha Clínica Completa": {
        "explain": (
            "Guarda lista de pacientes con varios parámetros en JSON.\n"
            "Cada registro tiene IMC, HOMA, PAM y PaO2/FiO2."
        ),
        "code": """\
import json

def homa(g,i): return (g*i)/405
def pam(pas,pad): return (pas + 2*pad)/3

try:
    pacientes = []
    n = int(input("Pacientes: "))
    for i in range(n):
        p = {}
        p["nombre"] = input("Nombre: ")
        p["peso"] = float(input("Peso (kg): "))
        p["talla"] = float(input("Talla (m): "))
        p["glucosa"] = float(input("Glucosa (mg/dL): "))
        p["insulina"] = float(input("Insulina (µU/mL): "))
        p["pas"] = float(input("PAS: "))
        p["pad"] = float(input("PAD: "))
        p["pao2"] = float(input("PaO2: "))
        p["fio2"] = float(input("FiO2: "))
        p["imc"] = round(p["peso"]/(p["talla"]**2),2)
        p["homa"] = round(homa(p["glucosa"], p["insulina"]),2)
        p["pam"] = round(pam(p["pas"], p["pad"]),1)
        p["pafi"] = round(p["pao2"]/p["fio2"],1) if p["fio2"]!=0 else 0
        pacientes.append(p)
    with open("ficha_clinica.json","w") as f:
        json.dump(pacientes,f,indent=4)
    print("Guardado en ficha_clinica.json.")
except:
    print("Error creando ficha JSON.")
"""
    },
    # ========================================================
    # IMC EXPORTABLE (clickeable)
    # ========================================================

    "IMC Exportable - Básico": {
        "explain": (
            "Calcula IMC y lo guarda en archivo CSV.\n"
            "Incluye nombre, peso, talla, IMC y clasificación."
        ),
        "code": """\
import csv

def clasif_imc(imc):
    if imc < 18.5: return "Bajo peso"
    elif imc < 25: return "Normal"
    elif imc < 30: return "Sobrepeso"
    else: return "Obesidad"

try:
    n = int(input("Pacientes: "))
    with open("imc_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre", "Peso", "Talla", "IMC", "Estado"])
        for i in range(n):
            nom = input("Nombre: ")
            peso = float(input("Peso: "))
            talla = float(input("Talla: "))
            imc = peso / (talla**2)
            writer.writerow([nom, peso, talla, round(imc,2), clasif_imc(imc)])
    print("Archivo imc_export.csv creado correctamente.")
except:
    print("Error exportando IMC.")
"""
    },

    # ========================================================
    # HOMA-IR EXPORTABLE (clickeable)
    # ========================================================

    "HOMA-IR Exportable - Básico": {
        "explain": (
            "Calcula índice HOMA-IR, clasifica y exporta CSV.\n"
            "Usa la fórmula HOMA = (glucosa * insulina)/405."
        ),
        "code": """\
import csv
try:
    n = int(input("Pacientes: "))
    with open("homa_export.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre","Glucosa","Insulina","HOMA","Estado"])
        for i in range(n):
            nom = input("Nombre: ")
            glu = float(input("Glucosa (mg/dL): "))
            ins = float(input("Insulina (µU/mL): "))
            homa = (glu * ins) / 405
            estado = "Normal" if homa < 2.5 else "Resistencia" if homa < 4 else "Crítico"
            writer.writerow([nom, glu, ins, round(homa,2), estado])
    print("Archivo homa_export.csv creado.")
except:
    print("Error exportando HOMA.")
"""
    },

    # ========================================================
    # JSON (clickeable)
    # ========================================================

    "JSON - Guardar y Leer": {
        "explain": (
            "Ejemplo completo con JSON.\n"
            "Guarda varios pacientes con nombre, edad y glucosa.\n"
            "Luego lee y muestra los pacientes con glucosa >126."
        ),
        "code": """\
import json

try:
    pacientes = []
    n = int(input("Pacientes: "))
    for i in range(n):
        nom = input("Nombre: ")
        edad = int(input("Edad: "))
        glu = float(input("Glucosa: "))
        pacientes.append({"nombre": nom, "edad": edad, "glucosa": glu})

    with open("pacientes.json", "w") as f:
        json.dump(pacientes, f, indent=4)

    print("\\nArchivo pacientes.json creado.")
    print("Pacientes con glucosa alta (>126 mg/dL):")

    with open("pacientes.json", "r") as f:
        datos = json.load(f)
        for p in datos:
            if p["glucosa"] > 126:
                print("-", p["nombre"], ":", p["glucosa"])

except:
    print("Error en manejo de JSON.")
"""
    },

    # ========================================================
    # LEGENDARIOS (clickeable)
    # ========================================================

    "Legendarios - Exportación Total": {
        "explain": (
            "Calcula IMC, PAM, HOMA y PaO2/FiO2.\n"
            "Exporta CSV + JSON con todos los datos clínicos.\n"
            "Perfecto como plantilla para examen."
        ),
        "code": """\
import csv, json

def clasif_imc(imc):
    if imc < 18.5: return "Bajo peso"
    elif imc < 25: return "Normal"
    elif imc < 30: return "Sobrepeso"
    else: return "Obesidad"

try:
    datos = []
    n = int(input("Pacientes: "))
    with open("resumen.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre","IMC","PAM","HOMA","PaO2/FiO2","Riesgo"])
        for i in range(n):
            nom = input("Nombre: ")
            peso = float(input("Peso (kg): "))
            talla = float(input("Talla (m): "))
            pas = float(input("PAS: "))
            pad = float(input("PAD: "))
            glu = float(input("Glucosa: "))
            ins = float(input("Insulina: "))
            pao2 = float(input("PaO2: "))
            fio2 = float(input("FiO2: "))

            imc = peso/(talla**2)
            pam = (pas + 2*pad)/3
            homa = (glu*ins)/405
            pafi = pao2/fio2 if fio2 != 0 else 0
            riesgo = "ALTO" if (homa>4 or imc>30 or pafi<200) else "OK"

            writer.writerow([nom, round(imc,1), round(pam,1), round(homa,2), round(pafi,1), riesgo])
            datos.append({"nombre": nom, "IMC": imc, "PAM": pam, "HOMA": homa, "PaFi": pafi, "riesgo": riesgo})

    with open("resumen.json", "w") as jf:
        json.dump(datos, jf, indent=4)
    print("Exportación completada (CSV + JSON).")

except:
    print("Error exportando ficha legendaria.")
"""
    },


    # ========================================================
    # IMC / HOMA / METABOLISMO
    # ========================================================

    "IMC Exportable": {
        "explain": (
            "Calcula IMC y guarda los resultados en un archivo CSV.\n"
            "Incluye clasificación y encabezado."
        ),
        "code": """\
import csv

def clasif_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

try:
    n = int(input("Pacientes: "))
    with open("imc_resultados.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre", "Peso", "Talla", "IMC", "Clasificación"])
        for i in range(n):
            nom = input("Nombre: ")
            peso = float(input("Peso (kg): "))
            talla = float(input("Talla (m): "))
            imc = peso / (talla**2)
            writer.writerow([nom, peso, talla, round(imc,2), clasif_imc(imc)])
    print("Datos guardados en imc_resultados.csv")
except:
    print("Error al calcular IMC.")
"""
    },

    "HOMA-IR Exportable": {
        "explain": (
            "Calcula el índice HOMA-IR y exporta los resultados.\n"
            "Permite análisis metabólico en varios pacientes."
        ),
        "code": """\
import csv
try:
    n = int(input("Pacientes: "))
    with open("homa_ir.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Nombre", "Glucosa", "Insulina", "HOMA-IR", "Estado"])
        for i in range(n):
            nom = input("Nombre: ")
            glu = float(input("Glucosa (mg/dL): "))
            ins = float(input("Insulina (µU/mL): "))
            homa = (glu * ins) / 405
            estado = "Normal" if homa < 2.5 else "Resistencia" if homa < 4 else "Crítico"
            writer.writerow([nom, glu, ins, round(homa,2), estado])
    print("Archivo homa_ir.csv creado.")
except:
    print("Error generando reporte HOMA-IR.")
"""
    },

    # ========================================================
    # FUNCIÓN RENAL CON EXPORTACIÓN
    # ========================================================

    "eGFR Exportable": {
        "explain": (
            "Calcula eGFR y guarda un informe con riesgo renal.\n"
            "Incluye respaldo automático en TXT."
        ),
        "code": """\
import math, shutil

try:
    n = int(input("Pacientes: "))
    with open("egfr.csv", "w") as f:
        f.write("Nombre,Creatinina,Edad,eGFR,Riesgo\\n")
        for i in range(n):
            nom = input("Nombre: ")
            crea = float(input("Creatinina (mg/dL): "))
            edad = float(input("Edad: "))
            egfr = 175 * (crea ** -1.154) * (edad ** -0.203)
            riesgo = "RIESGO" if egfr < 60 else "OK"
            f.write(f"{nom},{crea},{edad},{round(egfr,1)},{riesgo}\\n")
    shutil.copy("egfr.csv", "egfr_respaldo.txt")
    print("Archivo egfr.csv creado y respaldo listo.")
except:
    print("Error en función renal.")
"""
    },

    # ========================================================
    # RESPIRATORIO CON EXPORTACIÓN
    # ========================================================

    "PaO2-FiO2 Exportable": {
        "explain": (
            "Calcula PaO2/FiO2 y guarda tabla de severidad.\n"
            "Incluye clasificación SDRA."
        ),
        "code": """\
import csv
try:
    n = int(input("Pacientes UCI: "))
    with open("respiratorio.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Paciente","PaO2","FiO2","Índice","Clasificación"])
        for i in range(n):
            nom = input("Paciente: ")
            pao2 = float(input("PaO2 (mmHg): "))
            fio2 = float(input("FiO2 (0.xx): "))
            if fio2 == 0:
                ind = 0
                clasif = "Inválido"
            else:
                ind = pao2 / fio2
                if ind < 100: clasif = "SDRA severo"
                elif ind < 200: clasif = "Moderado"
                elif ind < 300: clasif = "Leve"
                else: clasif = "OK"
            writer.writerow([nom, pao2, fio2, round(ind,1), clasif])
    print("Archivo respiratorio.csv guardado.")
except:
    print("Error en PaO2/FiO2.")
"""
    },

        # ========================================================
    # F U N C I Ó N   R E N A L  /  eGFR
    # ========================================================

    "eGFR - Básico": {
        "explain": (
            "Calcula una estimación simple de filtración glomerular (eGFR).\n"
            "Usa creatinina y edad.\n"
            "Sirve para saber si el riñón está filtrando bien.\n"
            "Lleva try/except, y solo evalúa 1 paciente."
        ),
        "code": """\
# Cálculo estimado de eGFR (filtración glomerular)
# Fórmula educativa tipo MDRD simplificada:
#   eGFR ≈ 175 * (crea^-1.154) * (edad^-0.203)
#   crea en mg/dL, edad en años

import math

try:
    crea = float(input("Creatinina (mg/dL): "))
    edad = float(input("Edad (años): "))

    egfr = 175 * (crea ** -1.154) * (edad ** -0.203)

    print("eGFR estimada ≈", round(egfr,1), "mL/min/1.73m2")

except:
    print("Error: ingresa valores numéricos válidos.")
"""
    },

    "eGFR - Normal": {
        "explain": (
            "Evalúa varios pacientes.\n"
            "Entrega su eGFR y clasifica riesgo renal:\n"
            " <60 sospecha deterioro.\n"
            "Te imprime tabla PACIENTE / eGFR / FLAG."
        ),
        "code": """\
# eGFR grupal con clasificación de riesgo renal

import math

try:
    n = int(input("¿Cuántos pacientes evaluar?: "))

    print("PAC\tCREA\tEDAD\teGFR\tRIESGO")
    print("-------------------------------------")

    for i in range(n):
        nombre = input("Nombre paciente: ")

        while True:
            try:
                crea = float(input("Creatinina (mg/dL): "))
                edad = float(input("Edad (años): "))
                break
            except:
                print("Dato inválido, inténtalo de nuevo.")

        egfr = 175 * (crea ** -1.154) * (edad ** -0.203)

        if egfr < 60:
            flag = "RIESGO RENAL"
        else:
            flag = "OK"

        print(i+1, "\\t", round(crea,2), "\\t", edad, "\\t", round(egfr,1), "\\t", flag)

except:
    print("Error procesando eGFR grupal.")
"""
    },

    "eGFR - Medio": {
        "explain": (
            "Calcula promedio de eGFR del grupo.\n"
            "Cuenta cuántos están bajo 60 (riesgo).\n"
            "Esto es ya mini informe nefro."
        ),
        "code": """\
# Estadística de función renal grupal

import math

try:
    n = int(input("Pacientes totales: "))

    suma = 0
    bajos60 = 0

    for i in range(n):
        while True:
            try:
                crea = float(input("Creatinina (mg/dL): "))
                edad = float(input("Edad (años): "))
                break
            except:
                print("Ingresa números válidos.")

        egfr = 175 * (crea ** -1.154) * (edad ** -0.203)
        suma += egfr
        if egfr < 60:
            bajos60 += 1

    prom = suma / n
    print("eGFR promedio del grupo:", round(prom,1))
    print("% con eGFR <60:", round(bajos60/n*100,1), "%")

except:
    print("No se pudo calcular el informe renal.")
"""
    },

    "eGFR - Complejo": {
        "explain": (
            "Toma paciente + creatinina + edad + diagnóstico base.\n"
            "Entrega una tabla final ORDENADA de peor riñón a mejor.\n"
            "Ojo: ordenamiento manual (burbuja), SIN .sort(). Esto les encanta porque evalúa lógica."
        ),
        "code": """\
# Ranking de severidad renal (menor eGFR = más crítico)
import math

try:
    n = int(input("Pacientes evaluados: "))

    pacientes = []  # lista de tuplas (nombre, dx, egfr)

    for i in range(n):
        nombre = input("Nombre: ")
        dx = input("Diagnóstico principal (ej: SEPSIS, IAM, ERC): ")

        while True:
            try:
                crea = float(input("Creatinina (mg/dL): "))
                edad = float(input("Edad (años): "))
                break
            except:
                print("Usa solo números válidos.")

        egfr = 175 * (crea ** -1.154) * (edad ** -0.203)

        pacientes.append([nombre, dx, egfr])

    # ordenar por egfr ascendente (peor función primero)
    for i in range(len(pacientes)):
        for j in range(i+1, len(pacientes)):
            if pacientes[j][2] < pacientes[i][2]:
                temp = pacientes[i]
                pacientes[i] = pacientes[j]
                pacientes[j] = temp

    print("\\nPACIENTE\tDX\t\teGFR\tFLAG")
    print("------------------------------------------")
    for p in pacientes:
        flag = "RIESGO" if p[2] < 60 else "OK"
        print(p[0], "\\t", p[1], "\\t", round(p[2],1), "\\t", flag)

except:
    print("Error generando ranking renal.")
"""
    },

    # ========================================================
    # R E S P I R A T O R I O  /  PaO2-FiO2
    # ========================================================

    "PaO2/FiO2 - Básico": {
        "explain": (
            "Calcula el índice PaO2/FiO2 para 1 paciente.\n"
            "Esto mide oxigenación.\n"
            "Si está <300 ya empieza a ser compromiso respiratorio."
        ),
        "code": """\
# Cálculo PaO2/FiO2 individual
try:
    pao2 = float(input("PaO2 (mmHg): "))
    fio2 = float(input("FiO2 (fracción, ej 0.21 aire ambiente): "))

    if fio2 == 0:
        print("FiO2 no puede ser 0.")
    else:
        indice = pao2 / fio2
        print("PaO2/FiO2 =", round(indice,1))
except:
    print("Error de ingreso (usa números).")
"""
    },

    "PaO2/FiO2 - Normal": {
        "explain": (
            "Calcula PaO2/FiO2 y clasifica severidad:\n"
            "<100 severo, <200 moderado, <300 leve, >=300 ok.\n"
            "Esto lo vieron en respiratorio crítico."
        ),
        "code": """\
# Clasificación de insuficiencia respiratoria según PaO2/FiO2

try:
    pao2 = float(input("PaO2 (mmHg): "))
    fio2 = float(input("FiO2 (ej 0.5): "))

    if fio2 == 0:
        print("FiO2 inválida.")
    else:
        ratio = pao2 / fio2
        print("PaO2/FiO2 =", round(ratio,1))

        if ratio < 100:
            print("Insuficiencia respiratoria GRAVE / SDRA severo")
        elif ratio < 200:
            print("Insuficiencia MODERADA")
        elif ratio < 300:
            print("Insuficiencia LEVE")
        else:
            print("Oxigenación aceptable")

except:
    print("Error de entrada numérica.")
"""
    },

    "PaO2/FiO2 - Medio": {
        "explain": (
            "Ingresa varios pacientes de UCI.\n"
            "Muestra tabla con índice y nivel de gravedad.\n"
            "Esto ya parece pase de visita UCI respiratoria."
        ),
        "code": """\
# PaO2/FiO2 grupal con bandera de gravedad

try:
    n = int(input("¿Cuántos pacientes UCI?: "))

    print("PAC\tPaO2\tFiO2\tINDICE\tGRAVEDAD")
    print("---------------------------------------------")

    for i in range(n):
        nombre = input("Nombre/ID paciente: ")

        while True:
            try:
                pao2 = float(input("PaO2 (mmHg): "))
                fio2 = float(input("FiO2 (ej 0.6): "))
                break
            except:
                print("Dato inválido, inténtalo de nuevo.")

        if fio2 == 0:
            indice = 0
            gravedad = "FiO2 inválida"
        else:
            indice = pao2 / fio2
            if indice < 100:
                gravedad = "SDRA severo"
            elif indice < 200:
                gravedad = "Moderado"
            elif indice < 300:
                gravedad = "Leve"
            else:
                gravedad = "OK"

        print(i+1, "\\t", pao2, "\\t", fio2, "\\t", round(indice,1), "\\t", gravedad)

except:
    print("Error al procesar pacientes respiratorios.")
"""
    },

    "PaO2/FiO2 - Complejo": {
        "explain": (
            "Ordena pacientes de PEOR oxigenación a MEJOR.\n"
            "Útil tipo triage respiratorio: quién está más grave.\n"
            "Ordenamiento sin .sort() → evalúan que entiendes el algoritmo."
        ),
        "code": """\
# Ranking respiratorio por PaO2/FiO2 (menor índice = más grave)

try:
    n = int(input("Pacientes críticos a evaluar: "))

    datos = []  # [ [nombre, pao2, fio2, indice], ... ]

    for i in range(n):
        nombre = input("ID paciente: ")
        while True:
            try:
                pao2 = float(input("PaO2 (mmHg): "))
                fio2 = float(input("FiO2 (0.xx): "))
                break
            except:
                print("Ingresa solo números válidos.")
        if fio2 == 0:
            indice = 0
        else:
            indice = pao2 / fio2
        datos.append([nombre, pao2, fio2, indice])

    # ordenar ascendente por índice (peor primero)
    for i in range(len(datos)):
        for j in range(i+1, len(datos)):
            if datos[j][3] < datos[i][3]:
                aux = datos[i]
                datos[i] = datos[j]
                datos[j] = aux

    print("\\nPACIENTE\tPaO2/FiO2\tFLAG")
    print("--------------------------------")
    for row in datos:
        ind = row[3]
        if ind < 100:
            flag = "CRITICO"
        elif ind < 200:
            flag = "RIESGO"
        elif ind < 300:
            flag = "ATENTO"
        else:
            flag = "OK"
        print(row[0], "\\t", round(ind,1), "\\t", flag)

except:
    print("Error generando ranking respiratorio.")
"""
    },

    # ========================================================
    # M A T E M Á T I C A   /   P O L I N O M I O S   Y   R A Í C E S
    # ========================================================

    "Polinomio - Básico": {
        "explain": (
            "Evalúa un polinomio f(x)=3x^3-2x^2+3x-1 en un x dado por teclado.\n"
            "Esto es clásico de la parte matemática."
        ),
        "code": """\
# Evaluar polinomio simple en un punto x

def f(x):
    return 3*(x**3) - 2*(x**2) + 3*x - 1

try:
    x = float(input("Valor de x: "))
    y = f(x)
    print("f(x) =", y)
except:
    print("Ingresa un número válido para x.")
"""
    },

    "Polinomio - Normal": {
        "explain": (
            "Tabula f(x) en un rango [inicio, fin] con cierto paso.\n"
            "Entrega tabla x / f(x).\n"
            "Esto lo has visto antes (similar a 'tablar función')."
        ),
        "code": """\
# Tabla de valores f(x) en un rango

def f(x):
    return 3*(x**3) - 2*(x**2) + 3*x - 1

try:
    ini = float(input("x mínimo: "))
    fin = float(input("x máximo: "))
    paso = float(input("Paso (ej 0.5): "))

    print("x\tf(x)")
    print("--------------")

    x = ini
    while x <= fin + 1e-9:
        print(round(x,2), "\\t", round(f(x),4))
        x += paso

except:
    print("Error: ingresa números válidos.")
"""
    },

    "Polinomio - Medio": {
        "explain": (
            "Busca una raíz aproximada.\n"
            "Idea: si f(x) cambia de signo entre x y x+paso, hay raíz ahí.\n"
            "Esto le encanta a profes de cálculo numérico básico."
        ),
        "code": """\
# Búsqueda aproximada de raíz de f(x) en un rango
# Método: detección de cambio de signo

def f(x):
    return (x**3) - 4*x + 1  # puedes ajustar esta función

try:
    a = float(input("Límite inferior rango: "))
    b = float(input("Límite superior rango: "))
    paso = float(input("Paso de muestreo (ej 0.01): "))

    raiz_aprox = None
    x = a
    while x <= b:
        y1 = f(x)
        y2 = f(x+paso)

        if y1 == 0:
            raiz_aprox = x
            break
        if y1 * y2 < 0:
            raiz_aprox = (x + x+paso) / 2
            break

        x += paso

    if raiz_aprox is None:
        print("No se detectó raíz en el rango dado.")
    else:
        print("Raíz aproximada cerca de:", raiz_aprox)

except:
    print("Error en los datos numéricos.")
"""
    },

    "Polinomio - Complejo": {
        "explain": (
            "Ingresa una lista de valores de x que el profe ya te da (sin pedir rango),\n"
            "calcula f(x) para cada uno, y luego ordena las salidas de menor a mayor f(x).\n"
            "Esto mezcla: funciones + listas + ordenamiento manual."
        ),
        "code": """\
# Evaluar f(x) en varios puntos dados y ordenar por resultado

def f(x):
    return 2*(x**2) - 5*x + 1  # ejemplo cuadrático

try:
    n = int(input("¿Cuántos puntos x vas a ingresar?: "))
    pares = []  # guardaremos [x, f(x)]

    for i in range(n):
        while True:
            try:
                valx = float(input(f"x[{i}]: "))
                break
            except:
                print("Ingresa número válido.")
        pares.append([valx, f(valx)])

    # ordenar por f(x) ascendente sin .sort()
    for i in range(len(pares)):
        for j in range(i+1, len(pares)):
            if pares[j][1] < pares[i][1]:
                aux = pares[i]
                pares[i] = pares[j]
                pares[j] = aux

    print("\\n x\tf(x)")
    print("------------")
    for par in pares:
        print(par[0], "\\t", round(par[1],4))

except:
    print("Error procesando los puntos.")
"""
    },

    # ========================================================
    # L I S T A S   D E   D I F E R E N T E   T A M A Ñ O
    # ========================================================

    "Listas Tamaño - Básico": {
        "explain": (
            "Muestra cómo comparar dos listas aunque no tengan el mismo largo.\n"
            "Revisa solo hasta el mínimo largo.\n"
            "Esto evita que el programa se caiga con IndexError."
        ),
        "code": """\
# Comparar listas de diferente tamaño sin romperse

try:
    listaA = []
    listaB = []

    nA = int(input("¿Cuántos datos en lista A?: "))
    for i in range(nA):
        while True:
            try:
                listaA.append(float(input(f"A[{i}]: ")))
                break
            except:
                print("Número inválido.")

    nB = int(input("¿Cuántos datos en lista B?: "))
    for j in range(nB):
        while True:
            try:
                listaB.append(float(input(f"B[{j}]: ")))
                break
            except:
                print("Número inválido.")

    limite = min(len(listaA), len(listaB))
    print("\\nComparación A vs B (hasta índice válido):")
    for k in range(limite):
        print(f"idx {k}: A={listaA[k]}  B={listaB[k]}")

except:
    print("Error manejando las listas.")
"""
    },

    "Listas Tamaño - Normal": {
        "explain": (
            "Rellena la lista más corta con un valor neutro para igualar largo.\n"
            "Este truco se usa cuando quieres imprimir tabla alineada."
        ),
        "code": """\
# Emparejar dos listas de distinto largo rellenando con 0

try:
    A = []
    B = []

    nA = int(input("Largo A: "))
    for i in range(nA):
        A.append(input(f"A[{i}] texto o número: "))

    nB = int(input("Largo B: "))
    for j in range(nB):
        B.append(input(f"B[{j}] texto o número: "))

    # igualar largo rellenando con "VACIO"
    if len(A) < len(B):
        while len(A) < len(B):
            A.append("VACIO")
    elif len(B) < len(A):
        while len(B) < len(A):
            B.append("VACIO")

    print("\\nTABLA ALINEADA")
    print("IDX\tA\t\tB")
    print("--------------------------")
    for k in range(len(A)):
        print(k, "\\t", A[k], "\\t", B[k])

except:
    print("Error emparejando listas.")
"""
    },

    "Listas Tamaño - Medio": {
        "explain": (
            "Intersección de listas tipo 'quiénes se repiten'.\n"
            "Ejemplo clínico: nombres que están en UCI y también en AISLAMIENTO.\n"
            "Te pide usar loops y no librerías raras."
        ),
        "code": """\
# Intersección de dos listas (elementos comunes)

try:
    uci = []
    aislados = []

    n1 = int(input("Pacientes en UCI: "))
    for i in range(n1):
        uci.append(input("Nombre paciente UCI: ").strip().upper())

    n2 = int(input("Pacientes en aislamiento: "))
    for j in range(n2):
        aislados.append(input("Nombre paciente aislado: ").strip().upper())

    comunes = []
    for nombre in uci:
        if nombre in aislados and nombre not in comunes:
            comunes.append(nombre)

    print("\\nPacientes en UCI Y aislamiento:")
    if len(comunes) == 0:
        print("Nadie coincide.")
    else:
        for c in comunes:
            print("-", c)

except:
    print("Error buscando intersección.")
"""
    },

    "Listas Tamaño - Complejo": {
        "explain": (
            "Genera un informe con 3 listas: NOMBRE, DIAGNÓSTICO, GRAVEDAD.\n"
            "Luego ordena por GRAVEDAD (10 crítico primero).\n"
            "Esto es triage + ordenamiento + listas paralelas."
        ),
        "code": """\
# Informe clínico con ordenamiento por gravedad

try:
    n = int(input("¿Cuántos pacientes registras?: "))

    nombres = []
    dx = []
    gravedad = []

    for i in range(n):
        nom = input("Nombre: ").strip()
        diag = input("Dx principal: ").strip().upper()

        while True:
            try:
                g = float(input("Gravedad 0-10 (10 = crítico): "))
                break
            except:
                print("Ingresa número (0-10).")

        nombres.append(nom)
        dx.append(diag)
        gravedad.append(g)

    # burbuja manual sobre listas paralelas
    for i in range(n):
        for j in range(i+1, n):
            if gravedad[j] > gravedad[i]:
                gravedad[i], gravedad[j] = gravedad[j], gravedad[i]
                nombres[i],  nombres[j]  = nombres[j],  nombres[i]
                dx[i],        dx[j]      = dx[j],       dx[i]

    print("\\nPACIENTE\tDX\t\tGRAVEDAD")
    print("---------------------------------")
    for k in range(n):
        print(nombres[k], "\\t", dx[k], "\\t", gravedad[k])

except:
    print("Error generando informe clínico ordenado.")
"""
    },

    # ========================================================
    # L E G E N D A R I O S  (plantillas de 7.0)
    # ========================================================

    "Legendarios - Ficha Clínica Completa": {
        "explain": (
            "ESTO ES ORO PURO PARA LA PRUEBA.\n"
            "Ingresa datos de varios pacientes y calcula TODO:\n"
            "- IMC y estado nutricional\n"
            "- HOMA-IR y estado metabólico\n"
            "- PAM (presión arterial media)\n"
            "- PaO2/FiO2 y gravedad respiratoria\n"
            "Luego imprime tabla final estilo UCI.\n"
            "Solo con while/for/if/try, nada raro.\n"
            "Puedes borrar lo que no pidan y listo."
        ),
        "code": """\
# FICHA CLÍNICA MULTISISTEMA
# Incluye: IMC, HOMA-IR, PAM, PaO2/FiO2
# Todo protegido con try/except

def clasif_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    elif imc < 25:
        return "Normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidad"

def clasif_homa(homa):
    if homa >= 4.0:
        return "CRITICO"
    elif homa >= 2.5:
        return "RIESGO"
    else:
        return "OK"

def clasif_respiratorio(ind):
    if ind < 100:
        return "SDRA severo"
    elif ind < 200:
        return "Moderado"
    elif ind < 300:
        return "Leve"
    else:
        return "OK"

def pam(pas, pad):
    return (pas + 2*pad)/3

try:
    n = int(input("¿Cuántos pacientes?: "))

    print("\\nPAC\tNOMBRE\tIMC\tEST.IMC\tHOMA\tMETAB\tPAM\tOXIG\tRESP")
    print("--------------------------------------------------------------------------")

    for i in range(n):
        nombre = input("Nombre paciente: ")

        # Datos antropométricos
        while True:
            try:
                peso = float(input("Peso (kg): "))
                talla = float(input("Talla (m): "))
                break
            except:
                print("Error en peso/talla.")

        imc = peso / (talla**2)
        estado_imc = clasif_imc(imc)

        # Metabólico HOMA-IR
        while True:
            try:
                glu = float(input("Glucosa (mg/dL): "))
                ins = float(input("Insulina (µU/mL): "))
                break
            except:
                print("Error en glucosa/insulina.")

        homa = (glu * ins) / 405
        meta_estado = clasif_homa(homa)

        # Presión arterial media
        while True:
            try:
                pas = float(input("PAS sistólica (mmHg): "))
                pad = float(input("PAD diastólica (mmHg): "))
                break
            except:
                print("Error en presiones.")

        pam_val = pam(pas, pad)

        # Oxigenación
        while True:
            try:
                pao2 = float(input("PaO2 (mmHg): "))
                fio2 = float(input("FiO2 (0.xx): "))
                break
            except:
                print("Error en gases.")

        if fio2 == 0:
            oxi_ind = 0
        else:
            oxi_ind = pao2 / fio2
        resp_est = clasif_respiratorio(oxi_ind)

        print(
            i+1, "\\t",
            nombre, "\\t",
            round(imc,1), "\\t",
            estado_imc, "\\t",
            round(homa,2), "\\t",
            meta_estado, "\\t",
            round(pam_val,1), "\\t",
            round(oxi_ind,1), "\\t",
            resp_est
        )

except:
    print("Error generando ficha clínica completa.")
"""
    },

    "Legendarios - Triage Total Ordenado": {
        "explain": (
            "Esta es LA PLANTILLA DIOS.\n"
            "Hace un TRIAJE que mezcla respiratorio + renal + gravedad clínica.\n"
            "1) Pide datos de varios pacientes críticos.\n"
            "2) Calcula PaO2/FiO2 y eGFR.\n"
            "3) Les da un 'score de prioridad' (mientras más alto = más grave).\n"
            "4) Ordena pacientes de más grave a menos grave SIN usar sort().\n"
            "Si sale algo de ordenar prioridad en UCI → esto lo clavas."
        ),
        "code": """\
# TRIAGE TOTAL ORDENADO
# Integra función renal y respiratoria en un índice de prioridad

import math

try:
    n = int(input("¿Cuántos pacientes críticos?: "))

    # datos = [ [nombre, egfr, oxi, prioridad], ... ]
    datos = []

    for i in range(n):
        nombre = input("Nombre/ID paciente: ")

        # Datos renales
        while True:
            try:
                crea = float(input("Creatinina (mg/dL): "))
                edad = float(input("Edad (años): "))
                break
            except:
                print("Ingresa números válidos (crea/edad).")

        egfr = 175 * (crea ** -1.154) * (edad ** -0.203)

        # Datos respiratorios
        while True:
            try:
                pao2 = float(input("PaO2 (mmHg): "))
                fio2 = float(input("FiO2 (0.xx): "))
                break
            except:
                print("Ingresa números válidos (PaO2/FiO2).")

        if fio2 == 0:
            oxi = 0
        else:
            oxi = pao2 / fio2  # PaO2/FiO2

        # PRIORIDAD:
        #  - peor oxigenación (oxi bajo) aumenta prioridad
        #  - peor riñón (egfr bajo) aumenta prioridad
        #  fórmula didáctica:
        #   prioridad = (300 - oxi) + (120 - egfr)
        prioridad = (300 - oxi) + (120 - egfr)

        datos.append([nombre, egfr, oxi, prioridad])

    # Ordenar por prioridad DESC (mayor prioridad primero)
    for i in range(len(datos)):
        for j in range(i+1, len(datos)):
            if datos[j][3] > datos[i][3]:
                temp = datos[i]
                datos[i] = datos[j]
                datos[j] = temp

    print("\\nPAC\t eGFR\t PaO2/FiO2\tPRIORIDAD")
    print("----------------------------------------")
    for d in datos:
        print(
            d[0], "\\t",
            round(d[1],1), "\\t",
            round(d[2],1), "\\t",
            round(d[3],1)
        )

    print("\\nNota:")
    print("- eGFR bajo = riñón mal")
    print("- PaO2/FiO2 bajo = oxígeno mal")
    print("- PRIORIDAD más alta => paciente MÁS GRAVE primero")

except:
    print("Error generando triage total.")
"""
    },

    # ========================================================
    # G L U C O S A
    # ========================================================
    "Glucosa - Básico": {
        "explain":
            "Glucosa en ayunas de UN paciente.\n"
            "Clasifica en Normal / Prediabetes / Diabetes.\n"
            "Incluye try/except para que no se caiga si alguien escribe letras.\n"
            "Salud Esto es lo más clásico del certamen.",
        "code": """\
# Clasificación de glucosa en ayunas
# Criterio:
#   <100 mg/dL  -> Normal
#   100-125     -> Prediabetes
#   >=126       -> Diabetes

try:
    glucosa = float(input("Ingrese glucosa en ayunas (mg/dL): "))

    if glucosa < 100:
        print("Clasificación: Normal")
    elif glucosa < 126:
        print("Clasificación: Prediabetes")
    else:
        print("Clasificación: Diabetes")

except:
    print("Error: Debe ingresar un número válido (ej: 110.5)")
"""
    },

    "Glucosa - Normal": {
        "explain":
            "Múltiples pacientes.\n"
            "Calcula promedio, máximo y mínimo.\n"
            "Esto lo usan para describir un grupo.\n"
            "Incluye acumulador manual (suma) en for.",
        "code": """\
# Promedio, máximo y mínimo de glucosa en un grupo

try:
    n = int(input("¿Cuántos pacientes vas a ingresar?: "))

    glucosas = []
    for i in range(n):
        while True:
            try:
                g = float(input(f"Glucosa paciente {i+1} (mg/dL): "))
                glucosas.append(g)
                break
            except:
                print("Valor inválido. Ingresa número.")

    # Cálculo promedio, min, max SIN romperse
    suma = 0
    minimo = glucosas[0]
    maximo = glucosas[0]

    for g in glucosas:
        suma += g
        if g < minimo:
            minimo = g
        if g > maximo:
            maximo = g

    promedio = suma / len(glucosas)

    print("\\nResumen del grupo:")
    print("Promedio:", round(promedio,1), "mg/dL")
    print("Mínimo:", minimo, "mg/dL")
    print("Máximo:", maximo, "mg/dL")

except:
    print("Error inesperado. Revisa los datos.")
"""
    },

    "Glucosa - Medio": {
        "explain":
            "Clasifica cada paciente y cuenta cuántos son Normal / Prediabetes / Diabetes.\n"
            "Entrega porcentajes. Eso ya parece informe de salud pública.",
        "code": """\
# Distribución de estados glicémicos en el grupo

try:
    total = int(input("¿Cuántos pacientes en total?: "))

    normal = 0
    predi = 0
    diab = 0

    for i in range(total):
        while True:
            try:
                g = float(input(f"Glucosa paciente {i+1} (mg/dL): "))
                break
            except:
                print("Ingresa número válido por favor.")

        if g < 100:
            normal += 1
        elif g < 126:
            predi += 1
        else:
            diab += 1

    print("\\nResultados:")
    print("Normal:", normal, f"({normal/total*100:.1f}%)")
    print("Prediabetes:", predi, f"({predi/total*100:.1f}%)")
    print("Diabetes:", diab, f"({diab/total*100:.1f}%)")

except:
    print("No se pudo procesar el grupo.")
"""
    },

    "Glucosa - Complejo": {
        "explain":
            "Arma una tabla paciente a paciente.\n"
            "Muestra quién necesita 'ALERTA' (diabético).\n"
            "Esto es MUY parecido a una pauta de certamen largo.",
        "code": """\
# Tabla de glucosa por paciente + alerta

try:
    n = int(input("¿Cuántos pacientes?: "))

    nombres = []
    glucosas = []
    estados = []
    alertas = []

    for i in range(n):
        nombre = input(f"Nombre del paciente {i+1}: ")

        # forzar que la glucosa sea numérica
        while True:
            try:
                g = float(input("Glucosa (mg/dL): "))
                break
            except:
                print("Dato inválido, usa número.")

        # clasificar
        if g < 100:
            estado = "Normal"
            alerta = "OK"
        elif g < 126:
            estado = "Prediabetes"
            alerta = "Control"
        else:
            estado = "Diabetes"
            alerta = "ALERTA"

        nombres.append(nombre)
        glucosas.append(g)
        estados.append(estado)
        alertas.append(alerta)

    print("\\nPACIENTE\\tGLUCOSA\\tESTADO\\tSEGUIMIENTO")
    print("-------------------------------------------------")
    for i in range(nombres.__len__()):
        print(nombres[i], "\\t", glucosas[i], "\\t", estados[i], "\\t", alertas[i])

except:
    print("Error general al procesar pacientes.")
"""
    },

    # ========================================================
    # I M C  /  R I E S G O   M E T A B Ó L I C O
    # ========================================================
    "IMC - Básico": {
        "explain":
            "Calcula IMC de una persona.\n"
            "IMC = peso / talla^2.\n"
            "Incluye try/except.",
        "code": """\
# Cálculo de IMC individual

try:
    peso = float(input("Peso (kg): "))
    talla = float(input("Talla (m): "))

    imc = peso / (talla**2)
    print("IMC:", round(imc,2))

except:
    print("Dato inválido. Recuerda usar números (ej: 70.5)")
"""
    },

    "IMC - Normal": {
        "explain":
            "IMC + clasificación nutricional estándar (Bajo peso / Normal / Sobrepeso / Obesidad).",
        "code": """\
# IMC + Clasificación nutricional

try:
    peso = float(input("Peso (kg): "))
    talla = float(input("Talla (m): "))

    imc = peso / (talla**2)

    if imc < 18.5:
        clase = "Bajo peso"
    elif imc < 25:
        clase = "Normal"
    elif imc < 30:
        clase = "Sobrepeso"
    else:
        clase = "Obesidad"

    print("IMC:", round(imc,2), "| Estado:", clase)

except:
    print("Error en ingreso. Usa números válidos.")
"""
    },

    "IMC - Medio": {
        "explain":
            "Ingresa varios pacientes.\n"
            "Para cada uno: peso, talla, cintura, sexo.\n"
            "Evalúa riesgo metabólico por cintura (hombre >102 cm, mujer >88 cm).",
        "code": """\
# Perfil metabólico simple: IMC + riesgo por cintura

try:
    n = int(input("¿Cuántos pacientes?: "))

    for i in range(n):
        nombre = input(f"Nombre Paciente {i+1}: ")

        while True:
            try:
                peso = float(input("Peso (kg): "))
                talla = float(input("Talla (m): "))
                cintura = float(input("Perímetro cintura (cm): "))
                sexo = input("Sexo (MASCULINO/FEMENINO): ").upper()
                break
            except:
                print("Error. Ingresa números donde corresponde.")

        imc = peso / (talla**2)

        # Clasificación IMC
        if imc < 18.5:
            estado_imc = "Bajo peso"
        elif imc < 25:
            estado_imc = "Normal"
        elif imc < 30:
            estado_imc = "Sobrepeso"
        else:
            estado_imc = "Obesidad"

        # Riesgo por cintura
        if sexo == "MASCULINO":
            riesgo_cintura = "RIESGO" if cintura > 102 else "OK"
        else:
            riesgo_cintura = "RIESGO" if cintura > 88 else "OK"

        print("----- Resumen Paciente -----")
        print("Nombre:", nombre)
        print("IMC:", round(imc,1), "-", estado_imc)
        print("Cintura:", cintura, "cm |", riesgo_cintura)

except:
    print("Fallo en el registro de pacientes.")
"""
    },

    "IMC - Complejo": {
        "explain":
            "Calcula % de pacientes con sobrepeso/obesidad.\n"
            "Sirve para 'estado nutricional del grupo' en un pabellón / sala.",
        "code": """\
# % de pacientes en sobrepeso/obesidad dentro del grupo

try:
    total = int(input("¿Cuántos pacientes vas a evaluar?: "))

    sobrepeso_obesos = 0

    for i in range(total):
        while True:
            try:
                peso = float(input("Peso (kg): "))
                talla = float(input("Talla (m): "))
                break
            except:
                print("Dato inválido.")

        imc = peso / (talla**2)

        if imc >= 25:
            sobrepeso_obesos += 1

    porcentaje = (sobrepeso_obesos / total) * 100
    print("Sobrepeso+Obesidad:", round(porcentaje,1), "% del grupo")

except:
    print("Error general al analizar el grupo.")
"""
    },

    # ========================================================
    # P R E S I Ó N   A R T E R I A L
    # ========================================================
    "Presión - Básico": {
        "explain":
            "Toma presión ANTES y DESPUÉS de tratamiento de un paciente.\n"
            "Entrega cuánto bajó (reducción mmHg).",
        "code": """\
# Reducción de presión arterial en un paciente

try:
    presion_antes = float(input("Presión antes (mmHg): "))
    presion_despues = float(input("Presión después (mmHg): "))

    reduccion = presion_antes - presion_despues
    print("Reducción:", reduccion, "mmHg")

except:
    print("Error en los datos ingresados.")
"""
    },

    "Presión - Normal": {
        "explain":
            "Clasifica el resultado del tratamiento antihipertensivo:\n"
            " - Efectiva (>=20mmHg)\n"
            " - Moderada (10-19)\n"
            " - Nula (<10).",
        "code": """\
# Efectividad del tratamiento antihipertensivo

try:
    a = float(input("Presión antes (mmHg): "))
    d = float(input("Presión después (mmHg): "))

    dif = a - d

    if dif >= 20:
        clase = "Efectiva"
    elif dif >= 10:
        clase = "Moderada"
    else:
        clase = "Nula"

    print("Reducción:", dif, "mmHg |", clase)

except:
    print("Error: ingrese sólo números.")
"""
    },

    "Presión - Medio": {
        "explain":
            "Analiza un GRUPO.\n"
            "Calcula el promedio de reducción de presión.\n"
            "Esto es típico en taller grupal.",
        "code": """\
# Promedio de reducción de presión arterial en un grupo

try:
    n = int(input("¿Cuántos pacientes?: "))

    reducciones = []

    for i in range(n):
        while True:
            try:
                a = float(input("Antes (mmHg): "))
                d = float(input("Después (mmHg): "))
                reducciones.append(a-d)
                break
            except:
                print("Dato inválido, intenta otra vez.")

    total_red = 0
    for r in reducciones:
        total_red += r

    promedio = total_red / len(reducciones)

    print("Reducción promedio:", round(promedio,1), "mmHg")

except:
    print("No se pudo calcular promedio.")
"""
    },

    "Presión - Complejo": {
        "explain":
            "Entrega tabla estilo ficha clínica.\n"
            "Muestra cada paciente con: Antes / Después / Reducción / Clasificación.",
        "code": """\
# Tabla de respuesta al tratamiento antihipertensivo

try:
    n = int(input("¿Cuántos pacientes vas a evaluar?: "))

    print("PAC\tANTES\tDESP\tREDUCCION\tCLASIFICACION")
    print("--------------------------------------------------")

    for i in range(n):
        while True:
            try:
                a = float(input("Presión antes: "))
                b = float(input("Presión después: "))
                break
            except:
                print("Debes usar números válidos.")

        redu = a - b

        if redu >= 20:
            etiqueta = "Efectiva"
        elif redu >= 10:
            etiqueta = "Moderada"
        else:
            etiqueta = "Nula"

        print(i+1, "\\t", a, "\\t", b, "\\t", redu, "\\t\\t", etiqueta)

except:
    print("Error procesando las mediciones.")
"""
    },

    # ========================================================
    # F R E C U E N C I A   C A R D Í A C A
    # ========================================================
    "FC - Básico": {
        "explain":
            "Frecuencia cardíaca única.\n"
            "<60 = Baja, 60-100 = Normal, >100 = Alta.\n"
            "Esto sale siempre.",
        "code": """\
# Clasificación frecuencia cardíaca individual

try:
    fc = float(input("Frecuencia cardíaca (bpm): "))

    if fc < 60:
        estado = "Baja"
    elif fc <= 100:
        estado = "Normal"
    else:
        estado = "Alta"

    print("Estado FC:", estado)

except:
    print("Valor inválido.")
"""
    },

    "FC - Normal": {
        "explain":
            "Toma varias FC y saca el promedio y % de normales.\n"
            "Esto ya es mini informe.",
        "code": """\
# Análisis grupal de frecuencia cardíaca

try:
    n = int(input("¿Cuántos pacientes?: "))

    datos = []
    for i in range(n):
        while True:
            try:
                valor = float(input(f"FC paciente {i+1} (bpm): "))
                datos.append(valor)
                break
            except:
                print("Ingresa un número, no letras.")

    # promedio
    suma = 0
    for f in datos:
        suma += f
    promedio = suma / len(datos)

    # % normales
    normales = 0
    for f in datos:
        if f >= 60 and f <= 100:
            normales += 1

    print("Promedio FC:", round(promedio,1), "bpm")
    print("% normales:", round(normales/len(datos)*100,1), "%")

except:
    print("Error en el análisis de FC.")
"""
    },

    "FC - Medio": {
        "explain":
            "Ordena las frecuencias de mayor a menor.\n"
            "Esto sirve para reportar las más críticas primero.",
        "code": """\
# Ordenar frecuencia cardíaca de mayor a menor

try:
    n = int(input("¿Cuántos valores?: "))

    fc_list = []
    for i in range(n):
        while True:
            try:
                valor = float(input(f"FC {i+1}: "))
                fc_list.append(valor)
                break
            except:
                print("Número inválido, intenta otra vez.")

    # ordenar descendente
    for i in range(len(fc_list)):
        for j in range(i+1, len(fc_list)):
            if fc_list[j] > fc_list[i]:
                aux = fc_list[i]
                fc_list[i] = fc_list[j]
                fc_list[j] = aux

    print("FC ordenadas (mayor a menor):", fc_list)

except:
    print("No se pudieron ordenar las FC.")
"""
    },

    "FC - Complejo": {
        "explain":
            "Incluye sexo y marca alerta si taquicardia.\n"
            "Imprime tipo ficha: Paciente, Sexo, FC, Estado.",
        "code": """\
# Ficha rápida de estado cardíaco

try:
    n = int(input("¿Cuántos pacientes?: "))

    print("PAC\tSEXO\tFC(bpm)\tESTADO")
    print("--------------------------------")

    for i in range(n):
        nombre_sexo = input("Sexo (MASCULINO/FEMENINO): ").upper()

        while True:
            try:
                fc = float(input("FC (bpm): "))
                break
            except:
                print("Ingresa solo números para FC.")

        if fc < 60:
            estado = "Bradicardia"
        elif fc <= 100:
            estado = "Normal"
        else:
            estado = "Taquicardia ADVERTENCIA"

        print(i+1, "\\t", nombre_sexo, "\\t", fc, "\\t", estado)

except:
    print("Error en la ficha cardíaca.")
"""
    },

    # ========================================================
    # H O M A - I R
    # ========================================================
    "HOMA-IR - Básico": {
        "explain":
            "Calcula HOMA-IR = (glucosa * insulina)/405\n"
            "Te lo preguntan como indicador de resistencia a la insulina.",
        "code": """\
# Cálculo de HOMA-IR individual

try:
    glu = float(input("Glucosa (mg/dL): "))
    ins = float(input("Insulina (uU/mL): "))

    homa = (glu * ins) / 405
    print("HOMA-IR:", round(homa,2))

except:
    print("Error en los datos.")
"""
    },

    "HOMA-IR - Normal": {
        "explain":
            "Clasifica si hay resistencia a la insulina.\n"
            "Corte didáctico: HOMA >= 2.5 => Resistencia.",
        "code": """\
# Detección de resistencia a la insulina con HOMA-IR

try:
    glu = float(input("Glucosa (mg/dL): "))
    ins = float(input("Insulina (uU/mL): "))

    homa = (glu * ins) / 405

    if homa >= 2.5:
        print("HOMA-IR:", round(homa,2), "| Estado: Resistencia")
    else:
        print("HOMA-IR:", round(homa,2), "| Estado: Normal")

except:
    print("Error: use solo números.")
"""
    },

    "HOMA-IR - Medio": {
        "explain":
            "Ingresa muchos pacientes.\n"
            "Cuenta cuántos tienen resistencia.\n"
            "Te da el % con resistencia.",
        "code": """\
# % de pacientes con resistencia insulínica

try:
    n = int(input("¿Cuántos pacientes?: "))

    resistencia = 0

    for i in range(n):
        while True:
            try:
                glu = float(input("Glucosa (mg/dL): "))
                ins = float(input("Insulina (uU/mL): "))
                break
            except:
                print("Dato inválido, inténtalo de nuevo.")

        homa = (glu * ins) / 405
        if homa >= 2.5:
            resistencia += 1

    print("Resistencia insulínica:",
          round(resistencia/n*100,1), "% del grupo")

except:
    print("Error al evaluar el grupo.")
"""
    },

    "HOMA-IR - Complejo": {
        "explain":
            "Clasifica 3 niveles:\n"
            "OK / Riesgo / CRÍTICO (HOMA >=4.0).\n"
            "Esto ya suena ficha clínica endocrino/metabólica.",
        "code": """\
# Screening metabólico avanzado

try:
    n = int(input("Pacientes a evaluar: "))

    print("PAC\tGLU\tINS\tHOMA\tFLAG")
    print("---------------------------------")

    for i in range(n):
        while True:
            try:
                glu = float(input("Glucosa (mg/dL): "))
                ins = float(input("Insulina (uU/mL): "))
                break
            except:
                print("Usa números válidos.")

        homa = (glu * ins) / 405

        if homa >= 4.0:
            flag = "CRITICO"
        elif homa >= 2.5:
            flag = "RIESGO"
        else:
            flag = "OK"

        print(i+1, "\\t", glu, "\\t", ins, "\\t", round(homa,2), "\\t", flag)

except:
    print("Error analizando resistencia.")
"""
    },

    # ========================================================
    # E V A / D O L O R
    # ========================================================
    "EVA - Básico": {
        "explain":
            "Escala de dolor EVA 0-10.\n"
            "Leve <=3 / Moderado 4-6 / Severo >=7.",
        "code": """\
# Clasificación de dolor EVA

try:
    eva = float(input("Dolor (0 a 10): "))

    if eva <= 3:
        print("Dolor leve")
    elif eva <= 6:
        print("Dolor moderado")
    else:
        print("Dolor severo")

except:
    print("Ingresa un número de 0 a 10.")
"""
    },

    "EVA - Normal": {
        "explain":
            "Toma varios pacientes y calcula % con dolor severo.\n"
            "Esto se usa para priorizar analgesia.",
        "code": """\
# % de pacientes con dolor severo

try:
    n = int(input("Cantidad de pacientes: "))
    severos = 0

    for i in range(n):
        while True:
            try:
                eva = float(input("Dolor (0-10): "))
                break
            except:
                print("Ingresa número válido 0-10.")

        if eva >= 7:
            severos += 1

    print("% Dolor severo:", round(severos/n*100,1), "%")

except:
    print("No se pudo evaluar el dolor.")
"""
    },

    "EVA - Medio": {
        "explain":
            "Tabla paciente por paciente con ALERTA para dolor severo.\n"
            "Esto es triage.",
        "code": """\
# Tabla de dolor por paciente con ALERTA

try:
    n = int(input("Pacientes a evaluar: "))

    print("PAC\tEVA\tCLASIF\tFLAG")
    print("---------------------------")

    for i in range(n):
        while True:
            try:
                eva = float(input("Dolor (0-10): "))
                break
            except:
                print("Número inválido.")

        if eva <=3:
            clas="Leve"; flag="OK"
        elif eva <=6:
            clas="Moderado"; flag="OBSERVAR"
        else:
            clas="Severo"; flag="ALERTA"

        print(i+1, "\\t", eva, "\\t", clas, "\\t", flag)

except:
    print("Error procesando EVA.")
"""
    },

    "EVA - Complejo": {
        "explain":
            "Calcula el promedio de dolor general.\n"
            "Esto se usa como 'dolor promedio de sala'.",
        "code": """\
# Dolor promedio en sala

try:
    n = int(input("Pacientes en sala: "))

    suma = 0
    for i in range(n):
        while True:
            try:
                eva = float(input("Dolor (0-10): "))
                suma += eva
                break
            except:
                print("Debe ser número entre 0 y 10.")

    prom = suma / n
    print("Dolor promedio del grupo:", round(prom,1))

except:
    print("No se pudo calcular el promedio de dolor.")
"""
    },

    # ========================================================
    # A D N  /  G E N Ó M I C A
    # ========================================================
    "ADN - Básico": {
        "explain":
            "Cuenta A, C, G, T en una secuencia.\n"
            "Esto cae mucho en genómica básica.",
        "code": """\
# Conteo de nucleótidos

try:
    seq = input("Secuencia ADN: ").strip().upper()

    A = seq.count("A")
    C = seq.count("C")
    G = seq.count("G")
    T = seq.count("T")

    print("A:",A,"C:",C,"G:",G,"T:",T)

except:
    print("Error leyendo la secuencia.")
"""
    },

    "ADN - Normal": {
        "explain":
            "Calcula %GC.\n"
            "%GC = (G+C)/largo *100.\n"
            "Indicador de estabilidad térmica del ADN.",
        "code": """\
# Contenido GC en %

try:
    seq = input("Secuencia ADN: ").strip().upper()
    largo = len(seq)

    if largo == 0:
        print("Secuencia vacía.")
    else:
        gc = (seq.count("G")+seq.count("C")) / largo * 100
        print("GC %:", round(gc,2))

except:
    print("Error al calcular GC%.")
"""
    },

    "ADN - Medio": {
        "explain":
            "Valida si la secuencia es ADN real (solo A,C,G,T).\n"
            "Muy común como pregunta: 'rechazar secuencias inválidas'.",
        "code": """\
# Validación de secuencia ADN

try:
    seq = input("Secuencia ADN: ").strip().upper()

    valida = True
    for base in seq:
        if base not in "ACGT":
            valida = False
            break

    if valida:
        print("Secuencia válida (ADN).")
    else:
        print("ERROR: contiene símbolos que NO son ADN.")

except:
    print("Error al validar la secuencia.")
"""
    },

    "ADN - Complejo": {
        "explain":
            "Compara varias secuencias alineadas\n"
            "y detecta posiciones donde hay mutación.\n"
            "Esto es un clásico 'detectar mutaciones'.",
        "code": """\
# Detección de mutaciones entre múltiples secuencias

try:
    n = int(input("¿Cuántas secuencias vas a ingresar?: "))

    secuencias = []
    for i in range(n):
        s = input(f"Secuencia {i+1}: ").strip().upper()
        secuencias.append(s)

    # Usar el largo mínimo para evitar crash por longitudes distintas
    min_len = len(secuencias[0])
    for s in secuencias:
        if len(s) < min_len:
            min_len = len(s)

    print("\\nMutaciones encontradas (posicion 1-basada):")
    for pos in range(min_len):
        bases = []
        for s in secuencias:
            if s[pos] not in bases:
                bases.append(s[pos])
        if len(bases) > 1:
            print("Posición", pos+1, "->", bases)

except:
    print("Error analizando mutaciones.")
"""
    },

    # ========================================================
    # U C I / G E S T I Ó N   D E   C A M A S   Y   P A C I E N T E S
    # ========================================================
    "UCI - Camas Básico": {
        "explain":
            "Define cuántas camas hay en la UCI.\n"
            "Inicializa todas como vacías.\n"
            "Esta lógica es MUY vista.",
        "code": """\
# Inicializar camas de UCI

try:
    n = int(input("Número TOTAL de camas UCI: "))

    camas_nombre = [""] * n   # nombre paciente en cada cama
    camas_estado = [""] * n   # estado clínico/diagnóstico

    print("Camas inicializadas en blanco.")
    print("Total camas:", n)

except:
    print("Error inicializando UCI.")
"""
    },

    "UCI - Camas Normal": {
        "explain":
            "Permite hospitalizar un paciente en una cama específica.\n"
            "Esto simula 'ingreso a UCI cama X con estado Y'.",
        "code": """\
# Ingreso de paciente a cama UCI específica

try:
    n = int(input("Total camas UCI: "))
    camas_nombre = [""] * n
    camas_estado = [""] * n

    cama = int(input("¿Qué cama vas a usar? (0 a n-1): "))
    if 0 <= cama < n:
        nombre = input("Nombre paciente: ")
        estado = input("Estado (CRITICO / ESTABLE / CUIDADO): ")

        camas_nombre[cama] = nombre
        camas_estado[cama] = estado

        print("Paciente ingresado en cama", cama)
    else:
        print("Cama inválida.")

except:
    print("Error gestionando camas.")
"""
    },

    "UCI - Camas Medio": {
        "explain":
            "Da ALTA a una cama (la limpia/deja vacía).\n"
            "Esto es clásico: 'liberar cama'.",
        "code": """\
# Liberar (dar de alta) una cama UCI

try:
    n = int(input("Total camas UCI: "))

    camas_nombre = ["Paciente A","Paciente B","", "Paciente C"]
    camas_estado = ["CRITICO","ESTABLE","", "CUIDADO"]

    cama = int(input("¿Qué cama liberar? (0 a n-1): "))

    if 0 <= cama < n:
        camas_nombre[cama] = ""
        camas_estado[cama] = ""
        print("Cama", cama, "liberada.")
    else:
        print("Cama inválida.")

    print("\\nEstado actual de la UCI:")
    print("CAMA | NOMBRE           | ESTADO")
    print("-----+------------------+-----------")
    for i in range(n):
        print(i, "   |", camas_nombre[i], " "*(16-len(camas_nombre[i])), "|", camas_estado[i])

except:
    print("Error al liberar cama.")
"""
    },

    "UCI - Camas Complejo": {
        "explain":
            "Genera una tabla completa de la UCI listando cada cama.\n"
            "Formato tipo reporte de turno clínico.",
        "code": """\
# Listar todas las camas UCI en formato tabla

try:
    n = int(input("Total camas UCI: "))

    camas_nombre = []
    camas_estado = []

    for i in range(n):
        nom = input(f"Nombre paciente cama {i} (ENTER si vacía): ").strip()
        est = input(f"Estado cama {i} (CRITICO/ESTABLE/etc): ").strip()
        camas_nombre.append(nom)
        camas_estado.append(est)

    print("\\n===== ESTADO UCI =====")
    print("CAMA | PACIENTE               | ESTADO")
    print("-----+------------------------+-----------------")
    for i in range(n):
        nom = (camas_nombre[i] + " " * 24)[:24]
        est = (camas_estado[i] + " " * 15)[:15]
        print(f"{i:4d} | {nom} | {est}")

except:
    print("Error generando el reporte de UCI.")
"""
    },

    # ========================================================
    # B A S E   D E   D A T O S   D E   P A C I E N T E S
    # (enfermedad asignada a cada uno)
    # ========================================================
    "Base Pacientes - Básico": {
        "explain":
            "Crea listas paralelas con nombre y diagnóstico principal.\n"
            "Muestra todos. Esto ya es mini 'base de datos'.",
        "code": """\
# Mini base de datos de pacientes y diagnóstico

try:
    n = int(input("¿Cuántos pacientes cargarás?: "))

    nombres = []
    dx = []

    for i in range(n):
        nom = input("Nombre paciente: ")
        diag = input("Diagnóstico (ej: Neumonía, IAM, Sepsis): ")
        nombres.append(nom)
        dx.append(diag)

    print("\\nLISTADO DE PACIENTES:")
    for i in range(n):
        print("-", nombres[i], "=>", dx[i])

except:
    print("Error creando la base de pacientes.")
"""
    },

    "Base Pacientes - Normal": {
        "explain":
            "Permite buscar quiénes tienen una enfermedad específica.\n"
            "Ej: 'dame todos los que tienen Sepsis'.",
        "code": """\
# Buscar pacientes por diagnóstico

try:
    n = int(input("¿Cuántos pacientes registrarás?: "))

    nombres = []
    dx = []

    for i in range(n):
        nom = input("Nombre: ")
        diag = input("Diagnóstico: ").upper()
        nombres.append(nom)
        dx.append(diag)

    buscado = input("\\n¿Qué diagnóstico quieres filtrar?: ").upper()

    print("\\nPacientes con", buscado, ":")
    encontrado = False
    for i in range(n):
        if dx[i] == buscado:
            print("-", nombres[i])
            encontrado = True

    if not encontrado:
        print("Nadie con ese diagnóstico.")

except:
    print("Error al filtrar pacientes.")
"""
    },

    "Base Pacientes - Medio": {
        "explain":
            "Cuenta cuántos pacientes hay por diagnóstico.\n"
            "Eso es literalmente un mini censo de sala.",
        "code": """\
# Contar frecuencia de cada diagnóstico

try:
    n = int(input("¿Cuántos pacientes total?: "))

    dx = []

    for i in range(n):
        diag = input("Dx paciente (ej: SEPSIS, IAM): ").upper()
        dx.append(diag)

    # contar diagnósticos: haremos una lista de únicos
    unicos = []
    conteo = []

    for d in dx:
        if d not in unicos:
            unicos.append(d)
            conteo.append(1)
        else:
            idx = unicos.index(d)
            conteo[idx] += 1

    print("\\nRESUMEN DE DIAGNÓSTICOS:")
    for i in range(len(unicos)):
        print(unicos[i], "=>", conteo[i], "pacientes")

except:
    print("Error generando resumen de diagnósticos.")
"""
    },

    "Base Pacientes - Complejo": {
        "explain":
            "Ordena pacientes por prioridad clínica.\n"
            "Tú ingresas gravedad numérica (0=leve ... 10=crítico).\n"
            "Luego los ordena de más grave a menos grave.\n"
            "Esto es EXACTAMENTE estilo triage.",
        "code": """\
# TRIAGE: ordenar pacientes por gravedad reportada

try:
    n = int(input("¿Cuántos pacientes?: "))

    pacientes = []  # lista de tuplas (nombre, gravedad)

    for i in range(n):
        nom = input("Nombre paciente: ")

        while True:
            try:
                grav = float(input("Gravedad 0-10 (10 = crítico): "))
                break
            except:
                print("Ingresa número válido 0-10 por favor.")

        pacientes.append((nom, grav))

    # ordenar por gravedad descendente (crítico primero)
    for i in range(len(pacientes)):
        for j in range(i+1, len(pacientes)):
            if pacientes[j][1] > pacientes[i][1]:
                aux = pacientes[i]
                pacientes[i] = pacientes[j]
                pacientes[j] = aux

    print("\\nLISTA ORDENADA POR GRAVEDAD:")
    for p in pacientes:
        print(p[0], "->", p[1])

except:
    print("Error generando lista de prioridad clínica.")
"""
    },

    # ========================================================
    # H E R R A M I E N T A S   B A S E
    # ========================================================
    "Herramientas Base - Input Seguro": {
        "explain":
            "Plantilla ingreso() con try/except.\n"
            "La usas en todas las pruebas para no romper el programa con inputs malos.\n"
            "PUNTO ALTO EN LA RÚBRICA.",
        "code": """\
# Función universal ingreso() para capturar datos seguros

def ingreso(cartel, tipo="F"):
    while True:
        try:
            if tipo == "F":  # float
                num = float(input(cartel))
            elif tipo == "I":  # int
                num = int(input(cartel))
            else:  # texto libre
                num = input(cartel)
            return num
        except:
            print("X Valor inválido, intenta de nuevo.")

# Ejemplo de uso:
edad = ingreso("Edad del paciente: ", "I")
peso = ingreso("Peso (kg): ", "F")
nombre = ingreso("Nombre del paciente: ", "S")

print("Registro ok:", nombre, peso, "kg", edad, "años")
"""
    },

    "Herramientas Base - Bucles": {
        "explain":
            "Ejemplo claro de for y while.\n"
            "for: repetir N veces\n"
            "while: repetir hasta condición.\n"
            "Esto siempre lo preguntan de forma muy directa.",
        "code": """\
# Demostración de for y while

try:
    # FOR: pedir n números y sumar
    n = int(input("¿Cuántos números vas a sumar?: "))

    suma = 0
    for i in range(n):
        while True:
            try:
                x = float(input(f"Número {i+1}: "))
                suma += x
                break
            except:
                print("Ingresa un número válido.")
    print("Suma total =", suma)

    # WHILE: leer valores hasta que el usuario ingrese 0
    print("\\nIngresa valores (0 para terminar):")
    total = 0
    cuenta = 0
    while True:
        try:
            v = float(input("Valor: "))
        except:
            print("Dato inválido.")
            continue

        if v == 0:
            break

        total += v
        cuenta += 1

    if cuenta > 0:
        print("Promedio ingresado:", total/cuenta)
    else:
        print("No se ingresaron valores útiles.")

except:
    print("Error demostrando bucles.")
"""
    },

    "Herramientas Base - Listas Paralelas": {
        "explain":
            "Patrón de listas paralelas (misma posición = mismo paciente).\n"
            "Esto se usa en TODO: nombre[i], edad[i], imc[i] son la misma persona.",
        "code": """\
# Listas paralelas: mismo índice = misma persona

try:
    n = int(input("¿Cuántos pacientes?: "))

    nombres = []
    edades = []
    pesos = []

    for i in range(n):
        nom = input("Nombre: ")

        while True:
            try:
                ed = int(input("Edad: "))
                ps = float(input("Peso (kg): "))
                break
            except:
                print("Edad debe ser entera, peso numérico.")

        nombres.append(nom)
        edades.append(ed)
        pesos.append(ps)

    print("\\nTABLA PACIENTES")
    print("NOMBRE\\tEDAD\\tPESO")
    print("---------------------------")
    for i in range(n):
        print(nombres[i], "\\t", edades[i], "\\t", pesos[i])

except:
    print("Error creando las listas paralelas.")
"""
    },

    "Herramientas Base - Ordenamiento Manual": {
        "explain":
            "Ordenar una lista de menor a mayor SIN usar .sort().\n"
            "Esto te hace ver pro en la prueba.\n"
            "Se usa en triage, IMC, FC, etc.",
        "code": """\
# Ordenamiento ascendente manual (burbuja simple)

try:
    n = int(input("¿Cuántos valores?: "))

    datos = []
    for i in range(n):
        while True:
            try:
                x = float(input("Valor: "))
                datos.append(x)
                break
            except:
                print("Ingresa número válido.")

    # burbuja / intercambio
    for i in range(len(datos)):
        for j in range(i+1, len(datos)):
            if datos[j] < datos[i]:
                aux = datos[i]
                datos[i] = datos[j]
                datos[j] = aux

    print("Orden ascendente:", datos)
    print("Orden descendente:", datos[::-1])

except:
    print("Error ordenando datos.")
"""
    }
}


# ============================================================
# TKINTER APP
# ============================================================

class CodeForgeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("CodeForge Biomédico Master Study ")
        self.root.geometry("1300x780")
        self.root.configure(bg="#1a1a1a")

        self.font_title = font.Font(family="Consolas", size=13, weight="bold")
        self.font_btn   = font.Font(family="Consolas", size=10, weight="bold")
        self.font_text  = font.Font(family="Consolas", size=10)
        self.font_code  = font.Font(family="Consolas", size=10)

        self.current_key = None

        # Layout frames
        self.menu_frame = tk.Frame(self.root, bg="#1a1a1a", bd=1, relief="ridge")
        self.menu_frame.place(x=10, y=10, width=320, height=760)

        # contenedor con canvas + scrollbar para menú lateral
        self.menu_canvas = tk.Canvas(
            self.menu_frame,
            bg="#1a1a1a",
            highlightthickness=0,
            bd=0,
        )

        self.menu_scroll = tk.Scrollbar(
            self.menu_frame,
            orient="vertical",
            command=self.menu_canvas.yview,
            width=16,
        )
        self.menu_scroll.pack(side="right", fill="y")
        self.menu_canvas.configure(yscrollcommand=self.menu_scroll.set)
        self.menu_canvas.pack(side="left", fill="both", expand=True)

        self.menu_inner = tk.Frame(self.menu_canvas, bg="#1a1a1a")
        self.menu_window = self.menu_canvas.create_window(
            (0, 0), window=self.menu_inner, anchor="nw"
        )

        self.menu_inner.bind(
            "<Configure>",
            lambda event: self.menu_canvas.configure(
                scrollregion=self.menu_canvas.bbox("all")
            ),
        )

        self.menu_canvas.bind(
            "<Configure>",
            lambda event: self.menu_canvas.itemconfig(
                self.menu_window, width=event.width
            ),
        )

        # soporte para scroll con rueda del mouse
        self.menu_canvas.bind_all("<MouseWheel>", self._on_mousewheel_menu)
        self.menu_canvas.bind_all("<Button-4>", self._on_mousewheel_menu)
        self.menu_canvas.bind_all("<Button-5>", self._on_mousewheel_menu)

        self.right_top = tk.Frame(self.root, bg="#1a1a1a", bd=1, relief="ridge")
        self.right_top.place(x=340, y=10, width=950, height=200)

        self.right_bottom = tk.Frame(self.root, bg="#1a1a1a", bd=1, relief="ridge")
        self.right_bottom.place(x=340, y=220, width=950, height=550)

        # title / copy button in top panel
        self.label_title = tk.Label(
            self.right_top,
            text="Selecciona un código a la izquierda",
            bg="#1a1a1a",
            fg="#00ff99",
            font=self.font_title,
            anchor="w",
            justify="left",
        )
        self.label_title.pack(fill="x", padx=10, pady=10)

        # explanation text (top panel)
        self.exp_scroll = Scrollbar(self.right_top, orient="vertical")
        self.exp_text = Text(
            self.right_top,
            bg="#000000",
            fg="#00ffcc",
            font=self.font_text,
            wrap="word",
            height=6,
            yscrollcommand=self.exp_scroll.set,
            bd=0,
            padx=8,
            pady=8,
        )
        self.exp_text.pack(fill="both", expand=True, padx=(10,0), pady=(0,10))
        self.exp_scroll.config(command=self.exp_text.yview)
        self.exp_scroll.pack(side="right", fill="y")

        # code area + copy button (bottom panel)
        header_frame = tk.Frame(self.right_bottom, bg="#1a1a1a")
        header_frame.pack(fill="x")

        self.code_label = tk.Label(
            header_frame,
            text="Código listo para copiar / entregar",
            bg="#1a1a1a",
            fg="#00ffaa",
            font=self.font_title,
            anchor="w",
        )
        self.code_label.pack(side="left", padx=10, pady=10)

        self.copy_btn = tk.Button(
            header_frame,
            text="[Copiar] Copiar código",
            command=self.copy_code,
            bg="#2b2b2b",
            fg="#00ffcc",
            activebackground="#333333",
            activeforeground="#00ffaa",
            bd=1,
            relief="ridge",
            font=self.font_btn,
            cursor="hand2",
            padx=10,
            pady=4,
        )
        self.copy_btn.pack(side="right", padx=10, pady=10)

        self.code_scroll = Scrollbar(self.right_bottom, orient="vertical")
        self.code_text = Text(
            self.right_bottom,
            bg="#000000",
            fg="#00ffcc",
            insertbackground="#00ffcc",
            font=self.font_code,
            wrap="none",
            yscrollcommand=self.code_scroll.set,
            borderwidth=2,
            relief="sunken",
        )
        self.code_scroll.config(command=self.code_text.yview)
        self.code_text.pack(side="left", fill="both", expand=True, padx=(10,0), pady=(0,10))
        self.code_scroll.pack(side="right", fill="y", pady=(0,10))

        # fill initial text
        self.exp_text.insert(
            "end",
            " Bienvenido/a a CodeForge Biomédico Master Study.\n\n"
            "1. A la izquierda tienes TODOS los temas simulables en la prueba.\n"
            "2. Cada bloque ya viene con try/except (para que tu programa no reviente si ingresan algo raro).\n"
            "3. 'Básico' es directo tipo 1 paciente.\n"
            "   'Complejo' ya parece informe clínico / ficha UCI / triage.\n"
            "4. Usa el botón [Copiar] Copiar código para llevártelo.\n"
        )
        self.exp_text.config(state="disabled")

        self.build_menu_buttons()

    def build_menu_buttons(self):
        # agrupamos por tema (lo que está antes del " - ")
        # ejemplo: "Glucosa - Básico" -> tema "Glucosa"
        temas = {}
        for key in LESSONS:
            tema = key.split(" - ")[0]
            if tema not in temas:
                temas[tema] = []
            temas[tema].append(key)

        # mostramos TODO visible:
        for child in self.menu_inner.winfo_children():
            child.destroy()

        tk.Label(
            self.menu_inner,
            text=" TEMAS / NIVELES",
            bg="#1a1a1a",
            fg="#00ff99",
            font=self.font_title,
            anchor="w"
        ).pack(fill="x", padx=8, pady=(8,4))

        for tema in sorted(temas.keys()):
            # etiqueta tema
            tk.Label(
                self.menu_inner,
                text=tema.upper(),
                bg="#1a1a1a",
                fg="#00ffcc",
                font=self.font_btn,
                anchor="w"
            ).pack(fill="x", padx=8, pady=(10,2))

            # botones de niveles
            # mantenemos el orden Básico, Normal, Medio, Complejo
            order = ["Básico","Normal","Medio","Complejo"]
            # construir lista ordenada según ese orden
            ordered_keys = []
            for level in order:
                for full_key in temas[tema]:
                    if (" - " + level) in full_key:
                        ordered_keys.append(full_key)

            for full_key in ordered_keys:
                b = tk.Button(
                    self.menu_inner,
                    text=full_key,
                    command=lambda k=full_key: self.show_lesson(k),
                    bg="#2b2b2b",
                    fg="#00ffcc",
                    activebackground="#333333",
                    activeforeground="#00ffaa",
                    bd=1,
                    relief="ridge",
                    font=self.font_text,
                    cursor="hand2",
                    wraplength=260,
                    justify="left",
                    anchor="w",
                    padx=6,
                    pady=4,
                )
                b.pack(fill="x", padx=10, pady=2)

        # asegurar que el canvas conoce el tamaño total para mostrar la barra
        self.menu_inner.update_idletasks()
        self.menu_canvas.configure(scrollregion=self.menu_canvas.bbox("all"))

    def _on_mousewheel_menu(self, event):
        delta = getattr(event, "delta", 0)
        if delta > 0 or getattr(event, "num", None) == 4:
            self.menu_canvas.yview_scroll(-1, "units")
        elif delta < 0 or getattr(event, "num", None) == 5:
            self.menu_canvas.yview_scroll(1, "units")

    def show_lesson(self, key):
        self.current_key = key
        lesson = LESSONS[key]

        # título arriba
        self.label_title.config(
            text=f"{key}  |  Estudio y plantilla lista"
        )

        # explicación
        self.exp_text.config(state="normal")
        self.exp_text.delete("1.0", "end")
        self.exp_text.insert("end", lesson["explain"])
        self.exp_text.config(state="disabled")

        # código
        self.code_text.config(state="normal")
        self.code_text.delete("1.0", "end")
        self.code_text.insert("end", lesson["code"])
        self.code_text.config(state="normal")  # editable por ti mismo

    def copy_code(self):
        if self.current_key is None:
            messagebox.showinfo("Copiar", "Primero elige un código en el menú :)")
            return
        code_str = self.code_text.get("1.0", "end-1c")
        self.root.clipboard_clear()
        self.root.clipboard_append(code_str)
        messagebox.showinfo("Copiado", "Código copiado al portapapeles :)")


if __name__ == "__main__":
    root = tk.Tk()
    app = CodeForgeApp(root)
    root.mainloop()
