Simulador de Energía Mecánica
1. Descripción general
Simulador de energía mecánica en 2D que muestra cómo cambia la energía cinética de una partícula (bola) mientras se mueve bajo la acción de la gravedad.
El proyecto ayuda a visualizar conceptos básicos de física como velocidad, aceleración y energía cinética, pensado para estudiantes de secundaria/universidad y docentes.

2. Objetivos del proyecto
Objetivo general
Desarrollar un simulador interactivo de energía mecánica usando Python, POO y arquitectura MVC, que permita observar la variación de la energía cinética de una bola sometida a gravedad.

Objetivos específicos
Implementar un modelo de partícula con masa, posición y velocidad usando clases en Python.

Aplicar los cuatro pilares de la programación orientada a objetos (encapsulamiento, abstracción, herencia y polimorfismo).

Construir una interfaz gráfica simple con Flet que permita al usuario avanzar la simulación paso a paso.

3. Funcionalidades principales
 Mostrar la energía cinética actual de una bola en caída.

 Botón para avanzar la simulación en pasos de tiempo fijos.

 Permitir reiniciar la simulación.

 Permitir ajustar parámetros físicos (masa, altura inicial, etc.).

4. Arquitectura del software (MVC + POO)
4.1 Diseño MVC
Modelo (Model)
En la carpeta src/model/ están las clases de lógica de negocio:

Particula: representa un objeto físico con masa, posición y velocidad. Calcula energía cinética con el método get_energia_cinetica.

Bola(Particula): hereda de Particula y añade el efecto de la gravedad en el método actualizar.

Estas clases manejan las reglas de negocio: actualización del estado físico y cálculo de energía en cada paso de simulación.

Vista (View)
En src/view/interfaz_flet.py está la vista, implementada con Flet:

Clase InterfazFlet: configura la página, muestra el texto Energía cinética: 0 J﻿ y el botón Avanzar simulación﻿.

La vista se encarga de mostrar la información que entrega el controlador y de capturar las acciones del usuario (clic en el botón).

La vista no realiza cálculos de física ni accede directamente al modelo.

Controlador (Controller)
En src/controller/simulador_controller.py está el controlador:

Clase SimuladorController: crea una instancia de Bola y expone el método paso_simulacion.

Cuando la vista detecta un clic, llama a controller.paso_simulacion(), que actualiza el modelo (self.bola.actualizar(dt)) y devuelve la energía para que la vista actualice el texto.

Flujo: Usuario → Vista (botón) → Controlador → Modelo → Controlador → Vista (texto actualizado).

4.2 Aplicación de los pilares de POO
Encapsulamiento
En Particula se usan atributos internos _masa, _pos y _vel.
El método público get_energia_cinetica() devuelve la energía sin exponer los detalles del cálculo ni permitir modificar directamente los atributos internos.

Abstracción
Particula abstrae el concepto de objeto físico con masa, posición y velocidad, ocultando los detalles matemáticos (uso de numpy y operaciones vectoriales).
El resto del sistema solo necesita llamar a métodos como get_energia_cinetica() o actualizar(dt).

Herencia
Bola hereda de Particula (class Bola(Particula)) y reutiliza sus atributos y métodos básicos.
Añade su propio comportamiento al definir la gravedad y ajustar la velocidad y posición en actualizar.

Polimorfismo
En Particula se define actualizar(self, dt) como método base pensado para ser sobreescrito.
Bola redefine actualizar(self, dt) para que la velocidad vertical aumente por la gravedad y la posición cambie según la velocidad, permitiendo llamar genéricamente a objeto.actualizar(dt) y que cada subclase se comporte de forma diferente.

5. Librerías de Python utilizadas
flet: se utiliza para crear la interfaz gráfica del simulador (ventana, textos y botón).

numpy: se utiliza para manejar vectores de posición y velocidad y calcular la energía cinética mediante operaciones matemáticas eficientes.

6. Instalación y ejecución
bash
# Clonar el repositorio
git clone https://github.com/cmelendezcarrillo-png/energia-simulator
cd energia-simulator

# Crear y activar entorno virtual (Windows)
python -m venv .venv
.venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Ejecutar la aplicación
python -m src.main
7. Limitaciones y trabajo futuro
Limitaciones actuales:

El simulador solo calcula y muestra energía cinética, sin incluir energía potencial ni otros tipos de energía.

La visualización es básica (texto y botón), sin gráficos avanzados ni animaciones.

Posibles mejoras futuras:

Añadir energía potencial gravitatoria y mostrar la energía mecánica total.

Permitir modificar parámetros físicos desde la interfaz (masa, altura inicial, valor de la gravedad, etc.).

Incluir gráficos en tiempo real (energía vs tiempo, posición vs tiempo).

Crear más tipos de partículas que hereden de Particula con comportamientos distintos.

8. Checklist de POO y MVC
POO
 Tenemos al menos 3 clases con responsabilidades claras.

 Explicamos en este README cómo usamos encapsulamiento.

 Explicamos en este README cómo usamos abstracción.

 Explicamos qué herencias existen en el proyecto.

 Dimos al menos un ejemplo concreto de polimorfismo con código del proyecto.

MVC
 Tenemos al menos un módulo/carpeta model con clases de lógica de negocio.

 Tenemos un módulo/carpeta view para la interfaz (Flet).

 Tenemos un módulo/carpeta controller que conecta modelo y vista.

 La vista no accede directamente a los datos, lo hace a través del controlador.

 Documentamos en este README una explicación sencilla del flujo MVC.

 Usamos al menos una librería externa de Python (flet, numpy) y explicamos para qué.