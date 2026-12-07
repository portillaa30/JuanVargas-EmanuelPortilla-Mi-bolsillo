# JuanVargas-EmanuelPortilla-Mi-bolsillo
# MiBolsillo — Fondo de Empleados Unidos

Aplicación de consola desarrollada en **Python** para el registro, consulta y cálculo total de gastos de los asociados del Fondo de Empleados Unidos, aplicando un flujo colaborativo de control de versiones con **Git** y **GitHub**.

---

## 🔗 Enlace al repositorio en GitHub

* **Repositorio:** [https://github.com/portillaa30/JuanVargas-EmanuelPortilla-Mi-bolsillo]

---

## 👥 Integrantes y distribución del trabajo

| Integrante | Rol en Git / GitHub | Responsabilidades desarrolladas |
| :--- | :--- | :--- |
| **Emanuel Portilla** | Configuración inicial del repositorio local y remoto, creación de `main.py` (menú base), `.gitignore` y `README.md`. Desarrollo de la rama `feature/registrar-gasto`, participación en `fix/validar-valor`, resolución de conflictos/reversión y documentación. |
| **Juan Diego Vargas**  | Clonación del repositorio remoto, desarrollo de las opciones de listado y cálculo total en la rama `feature/listar-total`, participación en `fix/validar-valor`, pruebas de conflicto/`revert` y documentación. |

---

## ⚙️ Funcionalidades del programa (`main.py`)

1. **Registrar gasto (`feature/registrar-gasto`):** solicita descripción, categoría y valor del gasto.
2. **Listar gastos (`feature/listar-total`):** muestra en consola todos los gastos registrados.
3. **Ver total gastado (`feature/listar-total`):** suma y muestra el total acumulado y la cantidad de registros.
4. **Validar valor (`fix/validar-valor`):** impide registrar valores negativos, iguales a cero, vacíos o no numéricos.

### Ejecución local
Abre la carpeta en visual code y ejecuta el archivo main

---

### Comandos git utilizados

git config --global user.name / user.email: configura el nombre y correo del autor para identificar cada commit en el historial.

git init: inicializa el repositorio local de Git en la carpeta del proyecto.

git remote add origin : vincula el repositorio local con el repositorio remoto alojado en GitHub.

git clone : descarga una copia completa del repositorio remoto en el equipo del colaborador.

git branch / git checkout -b : crea nuevas ramas de trabajo (feature/registrar-gasto, feature/listar-total, fix/validar-valor) y permite cambiar entre ellas.

git branch -d : elimina localmente las ramas de funcionalidades una vez que ya fueron unidas a main.

git add : prepara los cambios modificados o creados en el área de preparación (staging) antes de confirmar.

git commit -m : guarda una versión de los cambios en el historial siguiendo Conventional Commits (feat:, fix:, docs:, style:, refactor:).

git push -u origin  / git push: envía los commits locales hacia el repositorio remoto en GitHub.

git pull origin main: descarga e integra los últimos cambios de la rama main remota para mantener ambos equipos sincronizados.

git merge : integra los cambios de una rama de trabajo hacia la rama actual (main).

git revert : crea un nuevo commit que deshace de forma segura los cambios de un commit anterior con error, conservando la trazabilidad en el historial.

git log --oneline / git status: permite inspeccionar el historial de commits y el estado actual de los archivos y ramas.

## Conflicto de merge

**¿Cómo se generó el conflicto?**
Ambos integrantes modificaron la misma línea en main.py (el encabezado/título del menú en mostrar_menu()) desde ramas distintas. Al integrar la primera rama en main y luego intentar hacer git merge de la segunda rama sobre main, Git detectó que la misma línea tenía dos versiones distintas y detuvo la fusión para resolverla manualmente.

## Opcion elegida y Justificacion

**Opcion elegida:**
Incoming Changes:"MIBOLSILLO-APP FINANCIERA"

**Motivo:** Era una mejor descripcion para ocupar el encabezado del texto

 **¿Porque no elegir las otras opciones?**
 -**Opcion 1:** "MI-BOLSILLO": porque era demasiado simple y no encajaba con una buena presentacion de la aplicacion
 -**Opcion 2:** "MI-BOLSILLO-APP DE MANEJO DE DINERO": Porque era demasiado rebuscada.

---

## Evidencias del flujo de trabajo

**1. Subida inicial (git push) y clonación (git clone)**

![Subida inicial git push](c:\Users\Mariana\Desktop\evidencias\Captura-evidencia_git_push.PNG)
![Clonacion del repositorio](C:\Users\Mariana\Desktop\evidencias\Evidencia3.PNG)

**2.Sincronizacion (git pull) y union de ramas(git merge)**
![Sincronizacion git pull](c:\Users\Mariana\Desktop\evidencias\evidencia2.PNG)
![Union de ramas](C:\Users\Mariana\Desktop\evidencias\Evidencia4.PNG)

**3.Resolucion de conflictos**

![Planteamiento de conflicto](C:\Users\Mariana\Desktop\evidencias\Conflicto1)
![Resolucion de conflicto](C:\Users\Mariana\Desktop\evidencias\conflicto2)

**4. Revision de commit con error(git revert)**
![Error causado intencionalmente](C:\Users\Mariana\Desktop\evidencias\error1)
![Resolucion del error con git revert](C:\Users\Mariana\Desktop\evidencias\error2)

**
