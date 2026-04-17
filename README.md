# APE 002

Este proyecto forma parte de la asignatura de Autómatas. Contiene una API construida con **FastAPI** que realiza operaciones sobre lenguajes formales (generación de cadenas, pertinencia, unión, concatenación, clausura de Kleene, crecimiento del lenguaje) y una interfaz gráfica simple contenida en `index.html`.

## Requisitos Previos

- Python 3.8+ instalado en tu sistema.
- Un navegador web moderno.

## Configuración del Entorno de Desarrollo

Es altamente recomendable utilizar un entorno virtual de Python para mantener aisladas las dependencias del proyecto.

1. **Crear el entorno virtual:**
   Abre una terminal en la raíz del proyecto y ejecuta:
   ```bash
   python3 -m venv venv
   ```

2. **Activar el entorno virtual:**
   - En **Linux / Pop!_OS / macOS**:
     ```bash
     source venv/bin/activate
     ```
   - En **Windows (Command Prompt)**:
     ```cmd
     venv\Scripts\activate.bat
     ```
   - En **Windows (PowerShell)**:
     ```powershell
     .\venv\Scripts\Activate.ps1
     ```

3. **Instalar dependencias necesarias:**
   Una vez que el entorno virtual esté activado (verás un `(venv)` en tu terminal), instala las dos librerías requeridas:
   ```bash
   pip install fastapi uvicorn
   ```

## Ejecución del Proyecto

### 1. Iniciar el Backend (API)
Con el entorno virtual activado, inicia el servidor de FastAPI ejecutando el archivo principal:
```bash
python back.py
```
> El servidor se iniciará en `http://localhost:8000`. 
> Puedes revisar la documentación autogenerada y probar los endpoints (Swagger UI) visitando `http://localhost:8000/docs`.

### 2. Abrir el Frontend
Simplemente haz doble clic o abre el archivo `index.html` en tu navegador web preferido.
*(Nota: Para que la interfaz funcione correctamente, el backend mencionado en el paso anterior debe estar en ejecución).*
