# 🍋 Restaurante Italiano Little Lemon

<div align="center">

[![HTML5](https://img.shields.io/badge/HTML5-E34C26?style=for-the-badge&logo=html5&logoColor=white)](https://developer.mozilla.org/es/docs/Web/HTML)
[![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)](https://developer.mozilla.org/es/docs/Web/CSS)
[![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)](https://developer.mozilla.org/es/docs/Web/JavaScript)
[![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Pillow](https://img.shields.io/badge/Pillow-Library-blue?style=for-the-badge&logo=python&logoColor=white)](https://pypi.org/project/Pillow/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg?style=for-the-badge)](https://opensource.org/licenses/MIT)
[![Open Source](https://img.shields.io/badge/Open%20Source-Love-orange?style=for-the-badge&logo=open-source-initiative&logoColor=white)](https://opensource.org/)

</div>

## 📋 Tabla de Contenido
- [Descripción del Proyecto](#descripcion)
- [Características Clave](#caracteristicas)
- [Requisitos Previos](#requisitos)
- [Instalación](#instalacion)
- [Uso](#uso)
- [Estructura del Proyecto](#estructura)
- [Personalización](#personalizacion)
- [Contribuciones](#contribuciones)
- [Agradecimientos](#agradecimientos)
- [Contacto](#contacto)
---
## <span id="descripcion"></span> 🎯 Descripción del Proyecto


**Little Lemon** es un sitio web moderno y responsivo para un restaurante italiano. Este proyecto combina **HTML5**, **CSS3** y **JavaScript** para crear una experiencia de usuario atractiva que muestra el menú, información del restaurante y elementos visuales cautivadores.

El proyecto incluye optimización de imágenes y un script Python para gestionar recursos multimedia de manera eficiente.



---

## <span id="caracteristicas"></span> ✨ Características Clave

✅ **Diseño Responsivo** - Se adapta perfectamente a dispositivos móviles, tablets y escritorio  
✅ **Galería de Platos** - Muestra tus mejores creaciones culinarias (pastas, pizzas, ensaladas, postres)  
✅ **Video de Fondo** - Elemento multimedia envolvente en la sección principal  
✅ **Navegación Intuitiva** - Menú fluido y fácil de usar  
✅ **Optimización de Performance** - CSS normalizado y JavaScript modular  
✅ **Herramientas de Automatización** - Script Python para redimensionar imágenes  
✅ **Código Limpio** - Estructura HTML semántica y CSS bien organizado  

---

## <span id="requisitos"></span> 🛠️ Requisitos Previos

Antes de comenzar, asegúrate de tener lo siguiente instalado:

- **Navegador Web Moderno** (Chrome, Firefox, Safari, Edge)
- **Editor de Código** (Visual Studio Code, Sublime Text, etc.)
- **Python 3.7+** (solo si utilizarás el script de redimensionamiento)
- **Git** (para clonar el repositorio)

---

## <span id="instalacion"></span> 🚀 Instalación

### Paso 1: Clonar el Repositorio

```bash
git clone https://github.com/JFrivasIngCode/restaurante-little-lemon.git
cd restaurante-little-lemon
```

### Paso 2: Instalar Dependencias de Python (Opcional)

Si deseas utilizar el script `redimensionar_todo.py`:

```bash
# Crear entorno virtual
python -m venv .venv

# Activar entorno virtual
# En Windows:
.venv\Scripts\activate
# En macOS/Linux:
source .venv/bin/activate

# Instalar dependencias
pip install Pillow  # Para procesamiento de imágenes
```

### Paso 3: Abrir el Proyecto

Simplemente abre el archivo `index.html` en tu navegador:

```bash
# Opción 1: Doble clic en index.html

# Opción 2: Usar un servidor local (recomendado)
python -m http.server 8000
# Luego visita: http://localhost:8000
```

---

## <span id="uso"></span> 🧑‍🍳 Uso

### Navegar por el Sitio Web

1. **Página Principal** - Accede a funcionalidades principales desde el navegador
2. **Menú de Platos** - Explora las diferentes categorías de platos
3. **Galería Visual** - Visualiza imágenes de alta calidad de tus creaciones

### Usar el Script de Redimensionamiento

```bash
# Redimensionar todas las imágenes de la carpeta img/
python redimensionar_todo.py

# El script optimizará automáticamente:
# - Tamaño de archivo
# - Dimensiones de imagen
# - Formato (WEBP para mejor compresión)
```

### Estructura de Archivos HTML

```html
<!-- Encabezado con navegación -->
<header>
    <nav>
        <!-- Menú de navegación -->
    </nav>
</header>

<!-- Sección principal con video -->
<section class="hero">
    <video src="img/bg_video.mp4"></video>
</section>

<!-- Galería de platos -->
<section class="gallery">
    <!-- Contenido dinámico con JavaScript -->
</section>
```

---

## <span id="estructura"></span> 📁 Estructura del Proyecto

```
restaurante-little-lemon/
├── index.html              # Página principal
├── css/
│   ├── normalize.css       # Estilos de normalización
│   └── style.css           # Estilos personalizados
├── js/
│   ├── app.js              # Lógica principal
│   └── app1.js             # Scripts adicionales
├── img/                    # Recursos multimedia
│   ├── bg_video.mp4        # Video de fondo
│   ├── ensalada*.webp      # Imágenes de ensaladas
│   ├── pasta*.webp         # Imágenes de pastas
│   ├── pizza*.webp         # Imágenes de pizzas
│   ├── postres*.webp       # Imágenes de postres
│   └── ...                 # Otros recursos
├── redimensionar_todo.py   # Script de optimización
├── .gitignore              # Configuración de Git
└── README.md               # Este archivo
```

---

## <span id="personalizacion"></span> 🎨 Personalización

### Cambiar Colores de Tema

Edita `css/style.css`:

```css
:root {
    --color-primary: #FFD700;      /* Color limón (dorado)*/
    --color-secondary: #2B5329;    /* Verde italiano */
    --color-accent: #D4522A;       /* Naranja/rojo */
    --font-family: 'Arial', sans-serif;
}
```

### Modificar el Contenido HTML

```html


<!-- Cambiar título del restaurante -->
<h1>Restaurante Little Lemon</h1>

<!-- Cambiar descripción del restaurante -->
<p>Disfruta de una experiencia culinaria única en nuestro restaurante Little Lemon. ¡Ven y pruébalo!</p>
```

### Modificar el Contenido de las Secciones

Edita `index.html` o `js/app.js` según sea necesario para actualizar el contenido de las secciones de ensaladas, pastas, pizzas y postres.

### Agregar Nuevas Imágenes

1. Coloca tus imágenes en la carpeta `img/`
2. Ejecuta: `python redimensionar_todo.py`
3. Actualiza las referencias en `index.html` o `js/app.js`

---
## <span id="contribuciones"></span> 🤝 Contribuciones

¡Las contribuciones son bienvenidas! Por favor:

1. Realiza un **Fork** del proyecto
2. Crea una rama para tu característica (`git checkout -b feature/AmazingFeature`)
3. Hace **Commit** de tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Sube tu rama (`git push origin feature/AmazingFeature`)
5. Abre un **Pull Request**

### Directrices de Contribución

- Mantén el código limpio y comentado
- Prueba tus cambios en diferentes navegadores
- Actualiza la documentación si es necesario
- Sigue los estándares de codificación del proyecto

---

## 📸 Demostración

### Visualización de la UI en Diferentes Dispositivos

1. Ejecuta: `python visualizacion_ui.py`
2. Abre el archivo `index.html` en diferentes dispositivos para ver cómo se ve la UI en diferentes tamaños de pantalla.

---

## 📝 Documentación

### Introducción

Bienvenido a Little Lemon, un restaurante de comida mediterránea que ofrece una experiencia culinaria única en la ciudad. Nuestro menú incluye una selección de ensaladas, pastas, pizzas y postres deliciosos y saludables. ¡Ven y pruébalo!

**Características en acción:**

- Navegación fluida y responsiva
- Efecto de video de fondo
- Galería de imágenes interactiva
- Diseño adaptable a diferentes pantallas

### Funcionalidades

- **Menú:** Explora nuestro menú variado y selecciona tus platos favoritos.
- **Reservas:** Reserva una mesa para disfrutar de una experiencia gastronómica inolvidable.
- **Contacto:** Envíanos tus comentarios y sugerencias para mejorar nuestro servicio.

---

## 🚀 Instalación

1. Clona el repositorio: `git clone https://github.com/JFrivasIngCode/little-lemon.git`
2. Instala las dependencias: `npm install`
3. Ejecuta la aplicación: `npm start`

---
## <span id="agradecimientos"></span> 🙏 Agradecimientos

Este proyecto fue desarrollado con pasión por la gastronomía italiana y la tecnología web moderna.

Agradecemos especialmente a:

- 👨‍💻 **Inspiración de JFrivas** - Por las ideas creativas
- 🎨 **Comunidad open-source** - Por las herramientas y librerías utilizadas
- 📸 **Fotógrafos** - Por las imágenes de alta calidad de los platos
- 🍝 **Tradición italiana** - Por la herencia culinaria que representa este proyecto

### Tecnologías Utilizadas

- [Normalize.css](https://necolas.github.io/normalize.css/) - Normalización CSS
- [Python](https://www.python.org/) - Automatización y procesamiento
- [Pillow](https://pypi.org/project/Pillow/) - Procesamiento de imágenes

---

## 📝 Licencia

Este proyecto está bajo la licencia **MIT**. Consulta el archivo `LICENSE` para más detalles.

---

## <span id="contacto"></span> 📬 Contacto

¿Preguntas o sugerencias?

- **Email:** [fredyrivas0714@.com](mailto:fredyrivas0714@.com)
- **LinkedIn:** [jfriva]
- **GitHub:** [JFrivasIngCode]
- **Website:** [https://jfrivasingcode.github.io/acerca-de-john-fredy-rivas/]

---

<div align="center">

**⭐ Si te gustó este proyecto, dale una estrella en GitHub ⭐**

Hecho con ❤️ Por JFrivas para amantes de la comida italiana y la tecnología web

</div>
