import sounddevice as sd
from scipy.io.wavfile import write

# Frecuencia de muestreo (número de muestras por segundo)
FRECUENCIA_MUESTREO = 44100  # 44.1 kHz, estándar de calidad de audio

# Solicitar al usuario la duración de la grabación en segundos
duracion_segundos = int(input("Ingrese la duración de la grabación en segundos: "))

print("Grabando...\n")

# Grabar audio con la duración y frecuencia de muestreo especificadas
# channels=2 → audio estéreo
grabacion = sd.rec(int(duracion_segundos * FRECUENCIA_MUESTREO),
                   samplerate = FRECUENCIA_MUESTREO,
                   channels = 2)

# Esperar a que la grabación termine antes de continuar
sd.wait()

# Guardar el archivo grabado en formato WAV
name = str(input("¿Cómo quieres que se llame el audio?: "))
write(name,".wav", FRECUENCIA_MUESTREO, grabacion)

print("Grabación finalizada.\nEl archivo 'out.wav' ha sido guardado.")
