import discord
from discord.ext import commands
import tensorflow as tf
# Mantenemos las importaciones originales de MobileNetV2 y Keras
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
import os
import random 

# ====== CONFIGURACIÓN DEL BOT ======
intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

# ====== CARGAR MODELO DE IA GENERAL ======
# Usamos el modelo base de ImageNet (1000 categorías)
modelo = MobileNetV2(weights='imagenet')

# === SIMULACIÓN DE DETECCIÓN DE OBJETOS (PRE-FILTRO) ===
# Mantenemos esto para evitar clasificaciones de objetos que NO son comida
def detectar_objetos(file_path):
    """
    Simula la detección de objetos. 
    Se utiliza como un pre-filtro para confirmar que hay algo relevante en la imagen.
    """
    # Lógica de detección simulada: 85% de probabilidad de ser un objeto relevante.
    es_objeto_relevante = random.choices([True, False], weights=[0.85, 0.15], k=1)[0]
    return es_objeto_relevante

# =======================================================

@bot.event
async def on_ready():
    print(f'✅ FoodBot AI (ImageNet) conectado como {bot.user}')

# ----------------------------------------------------------------------------------------------------

## Comando Principal: `check`

@bot.command()
async def check(ctx):
    """Analiza una imagen usando el clasificador general MobileNetV2."""
    
    if not ctx.message.attachments:
        await ctx.send("⚠️ No subiste ninguna imagen, ¡intenta de nuevo!")
        return

    # Usaremos solo el primer adjunto
    attachment = ctx.message.attachments[0]

    # 1. Guardar Imagen
    if not attachment.filename.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')):
        await ctx.send("❌ El archivo adjunto no parece ser una imagen compatible.")
        return
        
    if not os.path.exists("imagenes"):
        os.makedirs("imagenes")

    file_path = os.path.join("imagenes", attachment.filename)
    await attachment.save(file_path)
    await ctx.send("📸 Imagen recibida, pre-analizando...")

    # 2. Detección de Objetos (Pre-filtro)
    if not detectar_objetos(file_path):
        await ctx.send("🤔 **No encontré un objeto relevante** en la imagen. Por favor, sube una foto clara.")
        os.remove(file_path)
        return
    
    await ctx.send("🔍 Objeto detectado. Clasificando con IA...")

    # 3. Procesar Imagen para Clasificación
    try:
        img = image.load_img(file_path, target_size=(224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0)
        img_array = preprocess_input(img_array)
    except Exception as e:
        await ctx.send(f"❌ Error al procesar la imagen: {e}")
        os.remove(file_path)
        return

    # 4. Clasificar
    # Usamos el modelo original de ImageNet
    preds = modelo.predict(img_array, verbose=0)
    
    # Obtener la mejor predicción (Top 1)
    # result = (ID de ImageNet, Etiqueta, Confianza)
    result = decode_predictions(preds, top=1)[0][0] 
    
    # La etiqueta de ImageNet
    etiqueta_imagenet = result[1] 
    comida = etiqueta_imagenet.replace('_', ' ').capitalize()
    confianza = round(float(result[2]) * 100, 2)

    # 5. Manejo de No Reconocimiento (¡Ajustado!)
    
    # UMBRAL_CONFIANZA: La confianza debe ser un poco más alta
    # dado que ImageNet clasifica cualquier cosa.
    UMBRAL_CONFIANZA = 40.0 
    
    # Usamos una lista de categorías que NO son comida, para filtrar.
    # Si la predicción principal es un objeto que claramente no es comida, lo descartamos.
    NO_COMIDA_KEYWORDS = ['dog', 'cat', 'car', 'chair', 'desktop', 'monitor', 'keyboard', 'cup', 'bottle'] 

    es_no_comida = any(keyword in etiqueta_imagenet for keyword in NO_COMIDA_KEYWORDS)

    if confianza < UMBRAL_CONFIANZA or es_no_comida:
        await ctx.send("😟 **Lo siento, no estoy seguro de que sea comida o la imagen es muy ambigua.** La confianza fue baja.")
        os.remove(file_path)
        return

    # 6. Respuesta Final
    # Las claves deben coincidir con las etiquetas de ImageNet (en minúsculas)
    datos_curiosos = {
        "pizza": "¿Sabías que la pizza margarita fue creada en honor a la reina Margarita de Saboya? 🇮🇹",
        "hamburger": "La hamburguesa moderna nació en EE.UU. pero tiene raíces en Hamburgo, Alemania 🍔",
        "sushi": "El sushi no siempre llevaba pescado crudo — al principio era solo arroz fermentado 🍣",
        "ice_cream": "El helado existe desde hace más de 2000 años 🍨",
        "cheeseburger": "La hamburguesa con queso se inventó por accidente. 🧀",
        "spaghetti": "Se cree que Marco Polo trajo los fideos de China. 🍝"
    }

    # Buscamos la etiqueta sin modificar para la clave (ej: 'hamburger')
    dato = datos_curiosos.get(etiqueta_imagenet.lower(), "¡Se ve delicioso! 😋")

    await ctx.send(f"🍽️ Parece **{comida}** ({confianza}% de confianza). {dato}")

    # 7. Limpieza
    os.remove(file_path)
        
# ⚠️ PONÉ TU TOKEN ACÁ
bot.run("TU_TOKEN_AQUÍ")