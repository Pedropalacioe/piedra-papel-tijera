# Piedra, papel o tijera en Python

Proyecto integrador de **Lógica de Programación** de la Universidad Internacional del Ecuador (UIDE).

**Tema del proyecto:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas.

**Integrante:** Pedro Palacio  
**Fecha de elaboración:** 9 de diciembre de 2026

## Objetivo del sistema

Permitir que una persona juegue piedra, papel o tijera contra la computadora desde la consola y consulte su marcador después de cada ronda. El proyecto muestra cómo las reglas de un juego tradicional se pueden expresar mediante decisiones, bucles y funciones en Python.

## Funcionalidades

- Recibe la jugada del usuario y selecciona al azar la jugada de la computadora.
- Muestra ambas jugadas y determina si el jugador gana, pierde o empata.
- Lleva la cuenta de las victorias del jugador, las victorias de la computadora y los empates durante la partida.
- Permite corregir entradas inválidas y jugar varias rondas.
- Al salir, muestra el total de rondas válidas, el marcador final y el ganador general o el empate.

## Cómo jugar

Con Python 3 instalado, abre una terminal en la carpeta que contiene `main.py` y ejecuta:

```bash
python main.py
```

1. Escribe `1` para piedra, `2` para papel o `3` para tijera y pulsa Enter.
2. Revisa la jugada de la computadora, el resultado de la ronda y el marcador.
3. Escribe `s` para jugar otra ronda o `n` para ver el resumen final y salir.

## Lógica y pruebas

La función `determinar_resultado(jugador, computadora)` recibe ambas elecciones y devuelve `victoria`, `derrota` o `empate` desde la perspectiva del jugador. Se probaron las nueve combinaciones posibles, la acumulación del marcador y la recuperación ante entradas inválidas al elegir una jugada o decidir si continuar.
