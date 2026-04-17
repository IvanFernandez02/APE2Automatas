

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional


# ─────────────────────────────────────────────
# MODELOS DE ENTRADA
# ─────────────────────────────────────────────

class GenCadenasRequest(BaseModel):
    alfabeto: List[str]
    max_len: int

class PerteneciaRequest(BaseModel):
    cadena: str
    lenguaje: List[str]

class UnionRequest(BaseModel):
    L1: List[str]
    L2: List[str]

class ConcatenacionRequest(BaseModel):
    L1: List[str]
    L2: List[str]

class KleeneRequest(BaseModel):
    L: List[str]
    max_iter: int

class CrecimientoRequest(BaseModel):
    L: List[str]


# ─────────────────────────────────────────────
# GENERACIÓN DE CADENAS
# ─────────────────────────────────────────────

class GeneradorCadenas:
    
    @staticmethod
    def generar(alfabeto: List[str], max_len: int) -> List[str]:
        resultado = [""]

        for i in range(1, max_len + 1):
            nuevas = []
            for cadena in resultado:
                for simbolo in alfabeto:
                    nueva_cadena = cadena + simbolo
                    nuevas.append(nueva_cadena)
            resultado = resultado + nuevas

        # Eliminar duplicados manteniendo orden
        final = []
        for elemento in resultado:
            if elemento not in final:
                final.append(elemento)

        return final


# ─────────────────────────────────────────────
# PERTENENCIA
# ─────────────────────────────────────────────

class Pertenencia:

    @staticmethod
    def pertenece(cadena: str, lenguaje: List[str]) -> bool:
        for elemento in lenguaje:
            if elemento == cadena:
                return True
        return False


# ─────────────────────────────────────────────
# UNIÓN DE LENGUAJES
# ─────────────────────────────────────────────

class Union:

    @staticmethod
    def unir(L1: List[str], L2: List[str]) -> List[str]:
        resultado = list(L1)

        for elemento in L2:
            if elemento not in resultado:
                resultado.append(elemento)

        return resultado


# ─────────────────────────────────────────────
# CONCATENACIÓN
# ─────────────────────────────────────────────

class Concatenacion:

    @staticmethod
    def concatenar(L1: List[str], L2: List[str]) -> List[str]:
        resultado = []

        for x in L1:
            for y in L2:
                nueva = x + y
                resultado.append(nueva)

        return resultado


# ─────────────────────────────────────────────
# CLAUSURA DE KLEENE (L*)
# ─────────────────────────────────────────────

class KleeneStar:

    @staticmethod
    def kleene_star(L: List[str], max_iter: int) -> List[str]:
        resultado = [""]
        actual = [""]

        for i in range(1, max_iter + 1):
            nuevo = []

            for x in actual:
                for y in L:
                    cadena = x + y
                    nuevo.append(cadena)

            for elemento in nuevo:
                if elemento not in resultado:
                    resultado.append(elemento)

            actual = nuevo

        return resultado


# ─────────────────────────────────────────────
# KLEENE PLUS (L⁺)
# ─────────────────────────────────────────────

class KleenePlus:

    @staticmethod
    def kleene_plus(L: List[str], max_iter: int) -> List[str]:
        ks = KleeneStar.kleene_star(L, max_iter)
        resultado = []

        for elemento in ks:
            if elemento != "":
                resultado.append(elemento)

        return resultado


# ─────────────────────────────────────────────
# CRECIMIENTO DEL LENGUAJE
# ─────────────────────────────────────────────

class CrecimientoLenguaje:

    @staticmethod
    def analizar(L: List[str]) -> List[dict]:
        registros = []

        for i in range(1, 6):
            resultado = KleeneStar.kleene_star(L, i)
            registros.append({
                "iteracion": i,
                "cantidad": len(resultado),
                "cadenas": resultado
            })

        return registros


# ─────────────────────────────────────────────
# APP FASTAPI
# ─────────────────────────────────────────────

app = FastAPI(
    title="APE 002 - Lenguajes Formales",
    description="Análisis de Estructuras Formales y Clausura de Kleene",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {"mensaje": "APE 002 - Lenguajes Formales API activa"}


@app.post("/generar-cadenas")
def generar_cadenas(req: GenCadenasRequest):
    cadenas = GeneradorCadenas.generar(req.alfabeto, req.max_len)
    return {
        "alfabeto": req.alfabeto,
        "max_len": req.max_len,
        "total": len(cadenas),
        "cadenas": cadenas
    }


@app.post("/pertenencia")
def pertenencia(req: PerteneciaRequest):
    resultado = Pertenencia.pertenece(req.cadena, req.lenguaje)
    return {
        "cadena": req.cadena,
        "lenguaje": req.lenguaje,
        "pertenece": resultado
    }


@app.post("/union")
def union(req: UnionRequest):
    resultado = Union.unir(req.L1, req.L2)
    return {
        "L1": req.L1,
        "L2": req.L2,
        "union": resultado,
        "total": len(resultado)
    }


@app.post("/concatenacion")
def concatenacion(req: ConcatenacionRequest):
    resultado = Concatenacion.concatenar(req.L1, req.L2)
    return {
        "L1": req.L1,
        "L2": req.L2,
        "concatenacion": resultado,
        "total": len(resultado)
    }


@app.post("/kleene-star")
def kleene_star(req: KleeneRequest):
    resultado = KleeneStar.kleene_star(req.L, req.max_iter)
    return {
        "L": req.L,
        "max_iter": req.max_iter,
        "L_star": resultado,
        "total": len(resultado)
    }


@app.post("/kleene-plus")
def kleene_plus(req: KleeneRequest):
    resultado = KleenePlus.kleene_plus(req.L, req.max_iter)
    return {
        "L": req.L,
        "max_iter": req.max_iter,
        "L_plus": resultado,
        "total": len(resultado)
    }


@app.post("/crecimiento")
def crecimiento(req: CrecimientoRequest):
    registros = CrecimientoLenguaje.analizar(req.L)
    return {
        "L": req.L,
        "analisis": registros
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)