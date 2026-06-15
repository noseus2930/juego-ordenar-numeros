import pygame
import random


pygame.init()

# Configuración del tamaño de la ventana donde se iniciará el juego
ANCHO = 800
ALTO = 300
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Ordena los números del 1 al 10")

# Colores de las cuadriculas
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)
GRIS = (180, 180, 180)
AZUL = (100, 150, 255)
VERDE = (0, 255, 0)

fuente = pygame.font.SysFont(None, 50)

# crear la lista de forma aleatoria
numeros = list(range(1, 11))
random.shuffle(numeros)

# Posición seleccionada
seleccion = 0

# Tamaño de cuadros
ancho_cuadro = 70
alto_cuadro = 70
espacio = 5

ejecutando = True

while ejecutando:
    pantalla.fill(BLANCO)

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False

        if evento.type == pygame.KEYDOWN:

            # Mover selección
            if evento.key == pygame.K_RIGHT:
                seleccion = (seleccion + 1) % 10

            elif evento.key == pygame.K_LEFT:
                seleccion = (seleccion - 1) % 10

            # Intercambiar con el cuadro de la derecha
            elif evento.key == pygame.K_UP:
                if seleccion < 9:
                    numeros[seleccion], numeros[seleccion + 1] = (
                        numeros[seleccion + 1],
                        numeros[seleccion]
                    )

            # Intercambiar con el cuadro de la izquierda
            elif evento.key == pygame.K_DOWN:
                if seleccion > 0:
                    numeros[seleccion], numeros[seleccion - 1] = (
                        numeros[seleccion - 1],
                        numeros[seleccion]
                    )

    # Dibujar cuadros
    for i in range(10):
        x = 20 + i * (ancho_cuadro + espacio)
        y = 100

        # Verde si está en su posición correcta
        if numeros[i] == i + 1:
            color = VERDE
        else:
            color = GRIS

        pygame.draw.rect(
            pantalla,
            color,
            (x, y, ancho_cuadro, alto_cuadro)
        )

        # Resaltar selección
        if i == seleccion:
            pygame.draw.rect(
                pantalla,
                AZUL,
                (x, y, ancho_cuadro, alto_cuadro),
                4
            )

        texto = fuente.render(str(numeros[i]), True, NEGRO)
        rect_texto = texto.get_rect(
            center=(x + ancho_cuadro // 2, y + alto_cuadro // 2)
        )
        pantalla.blit(texto, rect_texto)

    # Verificar victoria
    if numeros == list(range(1, 11)):
        mensaje = fuente.render("¡¡LO LOGRASTE!!", True, VERDE)
        pantalla.blit(mensaje, (300, 20))

    pygame.display.flip()

pygame.quit()