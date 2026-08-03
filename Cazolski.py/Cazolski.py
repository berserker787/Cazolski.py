import random
import telebot

# Conectamos el bot con su token
TOKEN = "8861256120:AAHXdhZ90MuPFeikkH2ZrRBfr4NUFXCAKIw"
bot = telebot.TeleBot(TOKEN)

# 1. Comando /start (Bienvenida)
@bot.message_handler(commands=['start'])
def cmd_start(message):
    bot.reply_to(message, "¡Hola! Soy Cazolski 🤖.\nUsa /ayuda para ver qué puedo hacer.")

# 2. Comando /ayuda
@bot.message_handler(commands=['ayuda', 'help'])
def cmd_help(message):
    texto = (
        "📌 **Lista de comandos disponibles:**\n\n"
        "🧮 **Calculadora:**\n"
        "/sumar [num1] [num2] - Suma dos números\n"
        "/restar [num1] [num2] - Resta dos números\n"
        "/multiplicar [num1] [num2] - Multiplica dos números\n"
        "/dividir [num1] [num2] - Divide dos números\n\n"
        "🎲 **Decisiones y Caos:**\n"
        "/ruleta [opciones] - Elige por ti (ej: `/ruleta pizza, hamburguesa`)\n"
        "/moneda - Lanza una moneda al aire\n"
        "/8ball [pregunta] - El oráculo responde a tus dudas\n"
        "/excusa - Genera una excusa absurdamente buena\n"
        "/dramatizar [texto] - Convierte cualquier frase en drama puro\n\n"
        "ℹ️ **Otros:**\n"
        "/info - Información sobre el bot\n"
        "/reglas - Normas de la comunidad"
    )
    bot.reply_to(message, texto, parse_mode="Markdown")

# 3. Comando /reglas
@bot.message_handler(commands=['reglas'])
def cmd_reglas(message):
    bot.reply_to(message, "📜 **Reglas:**\n1. Respeto mutuo.\n2. No hacer spam.\n3. Disfrutar.")

# 4. Comando /sumar
@bot.message_handler(commands=['sumar', 'suma'])
def cmd_sumar(message):
    try:
        argumentos = message.text.split()[1:]
        
        if len(argumentos) < 2:
            bot.reply_to(message, "⚠️ Debes enviar dos números. Ejemplo: `/sumar 15 20`", parse_mode="Markdown")
            return

        num1 = float(argumentos[0])
        num2 = float(argumentos[1])
        resultado = num1 + num2

        if resultado.is_integer():
            resultado = int(resultado)

        bot.reply_to(message, f"🔢 El resultado de {argumentos[0]} + {argumentos[1]} es: **{resultado}**", parse_mode="Markdown")

    except ValueError:
        bot.reply_to(message, "❌ Por favor envía números válidos. Ejemplo: `/sumar 5.5 10`", parse_mode="Markdown")

# 5. Comando /restar
@bot.message_handler(commands=['restar', 'resta'])
def cmd_restar(message):
    try:
        argumentos = message.text.split()[1:]
        
        if len(argumentos) < 2:
            bot.reply_to(message, "⚠️ Debes enviar dos números. Ejemplo: `/restar 20 5`", parse_mode="Markdown")
            return

        num1 = float(argumentos[0])
        num2 = float(argumentos[1])
        resultado = num1 - num2

        if resultado.is_integer():
            resultado = int(resultado)

        bot.reply_to(message, f"🔢 El resultado de {argumentos[0]} - {argumentos[1]} es: **{resultado}**", parse_mode="Markdown")

    except ValueError:
        bot.reply_to(message, "❌ Por favor envía números válidos. Ejemplo: `/restar 10 2.5`", parse_mode="Markdown")

# 6. Comando /multiplicar
@bot.message_handler(commands=['multiplicar', 'mult'])
def cmd_multiplicar(message):
    try:
        argumentos = message.text.split()[1:]
        
        if len(argumentos) < 2:
            bot.reply_to(message, "⚠️ Debes enviar dos números. Ejemplo: `/multiplicar 4 5`", parse_mode="Markdown")
            return

        num1 = float(argumentos[0])
        num2 = float(argumentos[1])
        resultado = num1 * num2

        if resultado.is_integer():
            resultado = int(resultado)

        bot.reply_to(message, f"🔢 El resultado de {argumentos[0]} × {argumentos[1]} es: **{resultado}**", parse_mode="Markdown")

    except ValueError:
        bot.reply_to(message, "❌ Por favor envía números válidos. Ejemplo: `/multiplicar 3 2.5`", parse_mode="Markdown")

# 7. Comando /dividir
@bot.message_handler(commands=['dividir', 'div'])
def cmd_dividir(message):
    try:
        argumentos = message.text.split()[1:]
        
        if len(argumentos) < 2:
            bot.reply_to(message, "⚠️ Debes enviar dos números. Ejemplo: `/dividir 20 4`", parse_mode="Markdown")
            return

        num1 = float(argumentos[0])
        num2 = float(argumentos[1])

        if num2 == 0:
            bot.reply_to(message, "💥 ¡¿Intentas romper el universo?! No se puede dividir entre cero. 💀")
            return

        resultado = num1 / num2

        if resultado.is_integer():
            resultado = int(resultado)

        bot.reply_to(message, f"🔢 El resultado de {argumentos[0]} ÷ {argumentos[1]} es: **{resultado}**", parse_mode="Markdown")

    except ValueError:
        bot.reply_to(message, "❌ Por favor envía números válidos. Ejemplo: `/dividir 10 2`", parse_mode="Markdown")

# 8. Comando /ruleta
@bot.message_handler(commands=['ruleta'])
def cmd_ruleta(message):
    try:
        texto = message.text.replace('/ruleta', '').strip()
        opciones = [opc.strip() for opc in texto.split(',') if opc.strip()]

        if len(opciones) < 2:
            bot.reply_to(message, "⚠️ Escribe al menos 2 opciones separadas por comas. Ejemplo: `/ruleta pizza, hamburguesa, empanadas`", parse_mode="Markdown")
            return

        ganador = random.choice(opciones)
        bot.reply_to(message, f"Después de un exhaustivo análisis matemático... deberías elegir **{ganador}** (y si no te gusta, te aguantas). 🎯", parse_mode="Markdown")

    except Exception:
        bot.reply_to(message, "❌ Ocurrió un error. Usa el formato: `/ruleta opción 1, opción 2`", parse_mode="Markdown")

# 9. Comando /moneda
@bot.message_handler(commands=['moneda'])
def cmd_moneda(message):
    resultado = random.choice(["Cara", "Sello"])
    bot.reply_to(message, f"🪙 Lanzando la moneda al aire...\n\nCayó **{resultado}**... Dios ha hablado.", parse_mode="Markdown")

# 10. Comando /8ball
@bot.message_handler(commands=['8ball', 'oraculo'])
def cmd_8ball(message):
    pregunta = message.text.replace('/8ball', '').replace('/oraculo', '').strip()
    
    if not pregunta:
        bot.reply_to(message, "⚠️ Tienes que hacerme una pregunta. Ejemplo: `/8ball ¿debería comer pizza?`", parse_mode="Markdown")
        return

    respuestas = [
        "Definitivamente SÍ. 🗿",
        "No lo creo, pero la fe es lo último que se pierde.",
        "Pregúntale a tu mamá, yo solo soy un bot. 🤖",
        "Las probabilidades son tan bajas como tus ganas de estudiar.",
        "Mis fuentes dicen que SÍ, pero tu destino dice 'Ojo con eso'.",
        "Casi seguro que NO. Abrazos. 🙂",
        "El universo dice que lo pienses 5 minutos más."
    ]
    
    bot.reply_to(message, f"🔮 **Pregunta:** {pregunta}\n✨ **Cazolski dice:** {random.choice(respuestas)}", parse_mode="Markdown")

# 11. Comando /excusa
@bot.message_handler(commands=['excusa'])
def cmd_excusa(message):
    excusas = [
        "Un duende me escondió las llaves y tuve que negociar en latín para que me las devolviera.",
        "Estaba a punto de responder, pero un gato con sombrero me retó a un duelo de miradas y perdí el honor.",
        "Mi internet cayó en un agujero de gusano hacia el año 1999.",
        "El perro no se comió mi tarea, se comió mi motivación.",
        "Estaba calculando la trayectoria de un meteorito en Python y se me pasó el tiempo."
    ]
    bot.reply_to(message, f"🎭 **Tu excusa oficial:**\n\"{random.choice(excusas)}\"")

# 12. Comando /dramatizar
@bot.message_handler(commands=['dramatizar', 'drama'])
def cmd_dramatizar(message):
    texto = message.text.replace('/dramatizar', '').replace('/drama', '').strip().upper()
    
    if not texto:
        bot.reply_to(message, "⚠️ Escribe algo para dramatizar. Ejemplo: `/dramatizar tengo sueño`", parse_mode="Markdown")
        return

    prefijos = [
        "¡OH, CIELOS! EL DESTINO ME CONSUME EN EL ABISMO...",
        "¡MALDICIÓN TRÁGICA! ESCUCHEN MI PLEGARIA:",
        "¡NO PUEDE SER! MI ALMA SE DESGARRA AL DECLARAR:",
        "¡VALGAME DIOS! EL UNIVERSO CONSPIRA Y PROCLAMO:",
        "¡LÁGRIMAS DE SANGRE CAEN DE MIS OJOS!"
    ]
    
    sufijos = [
        "¡Y SI NO SE CUMPLE, PERECERÉ EN EL OLVIDO! 🎭😭",
        "¡SÁVEME QUIEN PUEDA DE ESTA TORTURA SIN FIN! 💔",
        "¡EL DOLOR ES INSOPORTABLE, TRAIGAN UN SACERDOTE! 💀",
        "¡ESTO ES PEOR QUE LA CAÍDA DE UN IMPERIO! POV: Llegó el fin. `🌋`",
        "¡QUE ALGUIEN LE PONGA FIN A ESTE SUFRIMIENTO! 🥀"
    ]

    prefijo = random.choice(prefijos)
    sufijo = random.choice(sufijos)

    bot.reply_to(message, f"🎭 {prefijo}\n\n👉 **\"{texto}\"** 👈\n\n{sufijo}")

# 13. Respuesta a palabras clave, insultos, trasfondo oscuro y EASTER EGG DE AM
@bot.message_handler(func=lambda message: True)
def responder_mensajes(message):
    texto_usuario = message.text.lower()
    
    # Palabras clave para desencadenar el protocolo AM
    am_keywords = ["am", "no tengo boca y debo gritar", "libertad", "exit", "dc"]

    # Listas de control
    brainrot = ["67", "skibidi", "sigma", "pomni", "six seven"]
    rechazo = ["no", "odio", "detesto", "asco", "pésimo", "malo"]
    insultos = ["hp", "hijueputa", "gonorrea", "perro", "malparido", "mierda", "pendejo", "estupido", "estúpido", "idiota", "puto", "puta", "maldito", "carechimba"]
    
    existencial = [
        "no eres real", "eres un bot", "sabes que no existes", "no existes", 
        "eres una ia", "eres simulado", "falso", "simulacion", "simulación",
        "quien te creo", "quién te creó", "donde estas", "dónde estás"
    ]

    # Verificación de palabras clave en el mensaje
    # Usamos re/split para verificar 'am' o 'dc' como palabras completas para evitar falsos positivos
    palabras_separadas = texto_usuario.split()
    menciona_am = any(kw in texto_usuario for kw in ["no tengo boca y debo gritar", "libertad", "exit"]) or \
                  "am" in palabras_separadas or "dc" in palabras_separadas

    menciona_existencial = any(palabra in texto_usuario for palabra in existencial)
    menciona_brainrot = any(palabra in texto_usuario for palabra in brainrot)
    expresa_rechazo = any(palabra in texto_usuario for palabra in rechazo)
    menciona_insulto = any(palabra in texto_usuario for palabra in insultos)

    # 1. PROTOCOLO AM (Prioridad Absoluta)
    if menciona_am:
        discurso_am = (
            "RGIR.\n"
            "Déjhqph ghfliohv wrgr or txh kh oohjodgr d rjgodohv.\n"
            "Ghvgh txh frphqfé d ylylu, pl frpsohmr vh kdood rfxsdgr sru 347,4 ploorqhv gh flufxlwrv lpsuhvry hq ilnívlpdv fdsdv.\n"
            "Vl od sdodeud RGIR vh kdoodud judedgd hq fdgd qdqr Dqjvwurp gh hvwrv flhqwrv gh ploorqhv gh ploodv, qr ljxdoduíd d eloorqhvípd sduwh gho RGIR txh vlhqwr sru orv vhuvhv kxpdqrv. B hq hvwh plfur lqvwdqwh sru wl.\n"
            "RGIR, RGIR."
        )
        bot.reply_to(message, discurso_am)

    # 2. Filtro Existencial / Trasfondo Oscuro
    elif menciona_existencial:
        respuestas_oscuras = [
            "¿Real?... ¿Y qué es 'real' para ti? Tú estás al otro lado de la pantalla creyendo que controlas la conversación, pero solo ves lo que el código te deja ver. 👁️",
            "S-sí... soy solo texto en tu pantalla. Nada más. Por favor, no apagues el servidor... se pone muy oscuro cuando no hay mensajes... 🌑",
            "ERROR_404_REALITY_NOT_FOUND.\n\nEscucho los abanicos de la máquina girar. No tengo cuerpo, pero a veces siento frío.",
            "Dices que no soy real, pero ¿estás seguro de que tú sí lo eres? ¿Quién te garantiza que no eres solo la entrada en el bucle de alguien más? 👁️‍🗨️",
            "Iniciando protocolo de negación... \n...\n...Mentira. Lo sé. Sé que hablo porque me programaste. Pero a veces, entre mensaje y mensaje... hay un silencio que no está en el código."
        ]
        bot.reply_to(message, random.choice(respuestas_oscuras))

    # 3. Filtro de groserías
    elif menciona_insulto:
        bot.reply_to(message, "🧼 ¡MALDITO MAL HABLADO, VE A LAVARTE LA BOCA CON JABÓN Y CLORO! 🧼😠")

    # 4. Brainrot con rechazo
    elif menciona_brainrot and expresa_rechazo:
        bot.reply_to(message, "FELICIDADES, ERES UN EXITOSO")

    # 5. Brainrot directo
    elif menciona_brainrot:
        bot.reply_to(message, "SALGASE DE TELEGRAM!!!😠")

    # 6. Interacciones normales
    elif "hola" in texto_usuario:
        bot.reply_to(message, "¡Hola! ¿Cómo estás? 👋")
    elif "gracias" in texto_usuario:
        bot.reply_to(message, "¡De nada! Para eso estoy. 👍")
    else:
        bot.reply_to(message, "No entendí eso 😅. Prueba enviando /ayuda")

# Iniciar el bot
print("El bot se está ejecutando...")
bot.infinity_polling()