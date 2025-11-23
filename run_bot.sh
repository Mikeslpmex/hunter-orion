#!/bin/bash

# Detener cualquier instancia previa del bot
pkill -f "python.*hunter-orion.py"

# Esperar un momento para asegurarse de que se detuvo
sleep 2

# Iniciar el bot
python ~/hunter-orion/hunter-orion.py
