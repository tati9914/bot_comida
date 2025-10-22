# 🤖 FoodBot AI: Clasificador de Comida en Discord

FoodBot AI es un bot de Discord capaz de analizar imágenes subidas por los usuarios y clasificarlas utilizando un modelo de Inteligencia Artificial (MobileNetV2) pre-entrenado en el dataset ImageNet. El bot incluye lógica mejorada para filtrar objetos irrelevantes y manejar clasificaciones de baja confianza.

## 🚀 Características Principales

* **Clasificación de Imágenes:** Utiliza el modelo **MobileNetV2** para identificar más de 1000 categorías, incluyendo una amplia variedad de comidas.
* **Pre-Filtro de Objetos:** Simula una capa de **detección de objetos (YOLO)** para reducir clasificaciones erróneas de elementos que no son comida.
* **Manejo de Baja Confianza:** Descarta clasificaciones con una confianza inferior al 40%, respondiendo con un mensaje de "no estoy seguro" para mejorar la fiabilidad.
* **Comando Único:** Interfaz simple a través del comando `$check`.

## 🛠️ Requisitos e Instalación

### 1. Requisitos del Sistema

* Python 3.8+
* Una cuenta de Discord y un token de bot.

### 2. Instalación de Dependencias

Se requiere instalar las siguientes librerías de Python. Es altamente recomendado utilizar un **entorno virtual** (`venv`) para aislar las dependencias.

```bash
# Crear y activar el entorno virtual (opcional, pero recomendado)
python -m venv venv
# En Windows:
.\venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate

# Instalar las librerías necesarias
pip install discord tensorflow numpy pillow
(pillow es necesario para que TensorFlow pueda cargar y manipular imágenes).⚙️ Configuración del BotObtener el Token: Crea una aplicación de bot en el Portal de Desarrolladores de Discord y obtén el Token de tu bot.Configurar el Código: Reemplaza el marcador de posición del token al final del script con tu token real.Python# 
⚠️ PONÉ TU TOKEN ACÁ
bot.run("TU_TOKEN_AQUÍ") 
Ejecutar el Bot: Inicia el bot desde tu terminal:Bashpython botia_m.py
📋 UsoEl bot responde al prefijo $.ComandoUsoDescripción$checkAdjunta una imagen y escribe $check en el mensaje.Analiza la imagen adjunta. El bot intentará clasificar la comida, dar un dato curioso y reportar el nivel de confianza.Ejemplos de RespuestaClasificación Exitosa: 🍽️ Parece **Hamburger** (92.5% de confianza). La hamburguesa moderna nació en EE.UU. pero tiene raíces en Hamburgo, Alemania 🍔Clasificación Baja (No Reconocimiento): 😟 **Lo siento, no estoy seguro de que sea comida o la imagen es muy ambigua.** La confianza fue baja.Filtro de Objeto: 🤔 **No encontré un objeto relevante** en la imagen. Por favor, sube una foto clara.⚠️ Nota Importante sobre la IA (ImageNet)Este bot utiliza MobileNetV2 pre-entrenado en ImageNet (un dataset de 1000 categorías generales).Modelo General: El bot clasifica una amplia gama de objetos (no solo comida).Umbral: Para mantener la precisión percibida, las predicciones con confianza menor a 40% son descartadas.Filtro Heurístico: Se utiliza un filtro simple (ej. NO_COMIDA_KEYWORDS) para evitar clasificaciones de objetos obvios que no son comida (sillas, coches, etc.), aunque no es un sustituto de un modelo de detección de objetos completo.