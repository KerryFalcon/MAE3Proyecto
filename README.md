# Maes3 - Plataforma de Aprendizaje Personalizada

Maes3 es una aplicación móvil innovadora enfocada en apoyar a los usuarios en el proceso de aprendizaje de distintas disciplinas de manera estructurada y personalizada. La plataforma utiliza inteligencia artificial para crear rutas de estudio dinámicas adaptadas a las necesidades y objetivos específicos de cada usuario.

## 🎯 Concepto

A diferencia de las aplicaciones tradicionales que únicamente presentan cursos o videos, Maes3 propone un sistema dinámico que:

- **Establece metas semanales** personalizadas para cada usuario
- **Proporciona retroalimentación constante** basada en IA
- **Se adapta a diferentes áreas del conocimiento** (programación, matemáticas, música, diseño)
- **Ofrece aprendizaje paso a paso** adaptado al ritmo individual
- **Maximiza la motivación** evitando la frustración

## 🏗️ Arquitectura del Sistema

### Backend
- **Django 4.2.7** - Framework principal del servidor
- **MongoDB con Djongo** - Base de datos NoSQL para flexibilidad de datos
- **Django REST Framework** - APIs RESTful
- **Celery + Redis** - Tareas asíncronas y cola de mensajes

### Frontend
- **Vue.js 3** - Framework reactivo para interfaces interactivas
- **Inertia.js** - Puente entre Django y Vue sin necesidad de API separada
- **Vite** - Herramientas de desarrollo y build
- **Tailwind CSS** - Framework de utilidades CSS
- **PrimeVue** - Componentes UI avanzados

### Machine Learning / AI
- **TensorFlow** - Framework de ML para recomendaciones personalizadas
- **NumPy & Pandas** - Procesamiento y análisis de datos
- **Scikit-learn** - Algoritmos de machine learning complementarios

### Cloud & Storage
- **Amazon S3 / DigitalOcean Spaces** - Almacenamiento de recursos multimedia
- **DigitalOcean** - Infraestructura de despliegue
- **Power BI** - Análisis avanzado de datos y visualización

## 📱 Características Principales

### 🎯 Personalización Inteligente
- Rutas de aprendizaje generadas por IA
- Recomendaciones basadas en progreso y preferencias
- Adaptación automática a diferentes estilos de aprendizaje
- Metas semanales dinámicas

### 📊 Seguimiento Avanzado
- Monitoreo detallado del progreso
- Métricas de desempeño en tiempo real
- Análisis de racha de aprendizaje
- Reportes semanales personalizados

### 🎮 Gamificación
- Sistema de puntos y niveles
- Logros y badges
- Desafíos semanales
- Comunidad de aprendizaje

### 📚 Contenido Multidisciplinar
- **Programación**: Python, JavaScript, desarrollo web, móvil
- **Matemáticas**: Álgebra, cálculo, estadística
- **Música**: Teoría, instrumentos, composición
- **Diseño**: UX/UI, gráfico, digital

## 🛠️ Instalación y Configuración

### Prerrequisitos
- Python 3.9+
- Node.js 16+
- MongoDB 5.0+
- Redis 6.0+
- Git

### 1. Clonar el Repositorio
```bash
git clone https://github.com/tuusuario/maes3.git
cd maes3
```

### 2. Configurar el Entorno Python
```bash
# Crear entorno virtual
python -m venv venv

# Activar entorno virtual (Windows)
venv\Scripts\activate
# Activar entorno virtual (macOS/Linux)
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 3. Configurar Node.js y Frontend
```bash
# Instalar dependencias de Node.js
npm install

# Construir assets para desarrollo
npm run dev
```

### 4. Configuración de Base de Datos

#### MongoDB Setup
```bash
# Instalar MongoDB localmente o usar MongoDB Atlas (cloud)
# Crear base de datos 'maes3_db'

# Configurar en .env:
DB_NAME=maes3_db
DB_HOST=mongodb://localhost:27017
```

### 5. Variables de Entorno
```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar .env con tus configuraciones
```

### 6. Migraciones y Setup Inicial
```bash
# Crear migraciones
python manage.py makemigrations

# Aplicar migraciones
python manage.py migrate

# Crear superusuario
python manage.py createsuperuser

# Cargar datos iniciales (opcional)
python manage.py loaddata initial_data.json
```

### 7. Iniciar Servicios

#### Terminal 1 - Django
```bash
python manage.py runserver
```

#### Terminal 2 - Vite (desarrollo)
```bash
npm run dev
```

#### Terminal 3 - Celery (opcional, para tareas asíncronas)
```bash
celery -A celery_app worker --loglevel=info
```

#### Terminal 4 - Redis (si es local)
```bash
redis-server
```

## 📁 Estructura del Proyecto

```
maes3/
├── maes3/                      # Configuración principal de Django
│   ├── settings.py            # Configuraciones del proyecto
│   ├── urls.py               # URLs principales
│   └── wsgi.py               # Configuración WSGI
├── apps/                      # Aplicaciones Django
│   ├── users/                # Gestión de usuarios y autenticación
│   ├── learning_paths/       # Rutas de aprendizaje y contenido
│   ├── progress/             # Seguimiento de progreso
│   ├── ai_recommendations/   # Motor de recomendaciones IA
│   ├── resources/            # Gestión de recursos multimedia
│   └── analytics/            # Análisis y reportes
├── resources/                # Assets del frontend
│   ├── js/                   # Código JavaScript/Vue.js
│   ├── css/                  # Estilos CSS
│   └── images/               # Imágenes
├── templates/                # Templates HTML
├── static/                   # Archivos estáticos generados
├── ml_models/                # Modelos de machine learning
├── logs/                     # Logs de la aplicación
├── requirements.txt          # Dependencias Python
├── package.json             # Dependencias Node.js
├── vite.config.js           # Configuración Vite
└── manage.py                # Herramienta de gestión Django
```

## 🔧 Comandos de Desarrollo

### Django
```bash
# Ejecutar tests
python manage.py test

# Crear app nueva
python manage.py startapp nueva_app

# Shell interactivo
python manage.py shell

# Colectar archivos estáticos
python manage.py collectstatic
```

### Frontend
```bash
# Desarrollo con hot reload
npm run dev

# Build para producción
npm run build

# Preview de producción
npm run preview
```

### Base de Datos
```bash
# Crear migración
python manage.py makemigrations app_name

# Ver SQL de migración
python manage.py sqlmigrate app_name 0001

# Limpiar base de datos
python manage.py flush
```

## 🧠 Sistema de IA y Machine Learning

### Recomendador de Rutas de Aprendizaje
El sistema utiliza TensorFlow para generar recomendaciones personalizadas basadas en:

- **Perfil del usuario**: Nivel de experiencia, áreas de interés, objetivos
- **Historial de progreso**: Lecciones completadas, tiempo invertido, calificaciones
- **Patrones de aprendizaje**: Horarios preferidos, ritmo, dificultades
- **Métricas de éxito**: Rutas completadas, logros obtenidos

### Generador de Retroalimentación Personalizada
- Análisis de desempeño semanal
- Identificación de fortalezas y áreas de mejora
- Sugerencias de metas para la siguiente semana
- Mensajes motivacionales adaptativos

## 🚀 Despliegue

### Producción con DigitalOcean

1. **Preparar para producción**:
```bash
# Variables de entorno de producción
DEBUG=False
ALLOWED_HOSTS=tudominio.com

# Build frontend
npm run build

# Colectar archivos estáticos
python manage.py collectstatic --noinput
```

2. **Docker (opcional)**:
```bash
# Construir imagen
docker build -t maes3 .

# Ejecutar contenedor
docker run -p 8000:8000 maes3
```

3. **Nginx + Gunicorn**:
```bash
# Instalar Gunicorn
pip install gunicorn

# Ejecutar con Gunicorn
gunicorn maes3.wsgi:application --bind 0.0.0.0:8000
```

## 📊 Monitoreo y Análisis

### Power BI Integration
La aplicación se integra con Power BI para análisis avanzado:

- **Dashboards de usuario**: Progreso individual, metas, logros
- **Análisis de contenido**: Popularidad de rutas, efectividad
- **Métricas del sistema**: Uso, retención, satisfacción
- **Reportes para educadores**: Desempeño grupal, áreas problemáticas

### Logging y Métricas
```python
# Configuración de logging en settings.py
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'INFO',
            'class': 'logging.FileHandler',
            'filename': 'logs/maes3.log',
        },
    },
    'loggers': {
        'maes3': {
            'handlers': ['file'],
            'level': 'DEBUG',
            'propagate': False,
        },
    },
}
```

## 🤝 Contribución

1. Fork el proyecto
2. Crear rama para feature (`git checkout -b feature/AmazingFeature`)
3. Commit los cambios (`git commit -m 'Add AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abrir Pull Request

### Estándares de Código
- **Python**: PEP 8, black para formateo
- **JavaScript**: ESLint + Prettier
- **Vue.js**: Vue Style Guide oficial
- **CSS**: Metodología BEM con Tailwind

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 📞 Contacto

**Equipo Maes3**
- Email: contacto@maes3.com
- Website: https://maes3.com
- Twitter: [@Maes3Learning](https://twitter.com/Maes3Learning)

## 🙏 Agradecimientos

- [Django](https://djangoproject.com/) - Framework web robusto
- [Vue.js](https://vuejs.org/) - Framework reactivo progresivo
- [Inertia.js](https://inertiajs.com/) - Puente moderno entre backend y frontend
- [TensorFlow](https://tensorflow.org/) - Plataforma de machine learning
- [Tailwind CSS](https://tailwindcss.com/) - Framework CSS utility-first
- [MongoDB](https://mongodb.com/) - Base de datos NoSQL flexible

---

**¡Construyamos el futuro del aprendizaje personalizado juntos! 🚀📚**
