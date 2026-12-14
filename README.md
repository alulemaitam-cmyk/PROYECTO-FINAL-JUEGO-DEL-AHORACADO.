Nombre del proyecto:

Juego del Ahorcado 
Integrantes:

Itam Gabriel Alulema Lema

Fecha

8 de diciembre de 2026

Objetivo del sistema

Desarrollar un Juego del Ahorcado en Python, organizado en módulos, que aplique la lógica de programación para repasar vocabulario tecnológico.

Descripción de funcionalidades

Menú: permite jugar o salir.

Palabra secreta: se elige al azar entre tres palabras.

Progreso: muestra las letras acertadas y guiones en las faltantes.

Intentos: permite 6 fallos por partida.

Validación: rechaza números, símbolos y varias letras a la vez.

Letras repetidas: avisa sin restar intentos.

Resultado: informa si el jugador gana o pierde.

Código del proyecto

main.py: archivo principal del juego.

funciones.py: funciones del juego.

Descripción del problema:

Quien inicia una carrera tecnológica encuentra vocabulario nuevo. Repasarlo solo leyendo puede ser monótono; este juego permite practicar su escritura con respuesta inmediata.

Herramientas utilizadas:

Python y el módulo random
Spyder 6
GitHub

Explicación de las funciones:


menu: no recibe ningún dato. Muestra las opciones y devuelve la que elige el usuario.

seleccionar_palabra: recibe la lista de palabras y devuelve una elegida al azar.

mostrar_palabra: recibe la palabra y las letras ingresadas, y devuelve el progreso con las letras acertadas y guiones.

verificar_letra: recibe una letra y la palabra. Devuelve True si la letra está y False si no.

ha_ganado: recibe la palabra y las letras ingresadas. Devuelve True si ya se descubrió toda la palabra y False si faltan letras.

mostrar_resultado: recibe los intentos y la palabra. Imprime el mensaje final y no devuelve ningún valor.
