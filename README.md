# Sabores de la Sierra

**Estudiante:** Segundo Armando Cali Velasco

## Descripción del sistema
Sistema básico de gestión de restaurante en Python aplicando Programación Orientada a Objetos mediante clases, constructores (`__init__`), método `__str__()`, importaciones entre módulos y separación de responsabilidades.

## Estructura del proyecto
restaurante_app/
├── modelos/
│   ├── producto.py
│   └── cliente.py
├── servicios/
│   └── restaurante.py
└── main.py

## Reflexión sobre modularización y separación de responsabilidades
Separar las entidades en `modelos/`, la gestión en `servicios/` y el arranque en `main.py` mantiene el código ordenado, facilita encontrar errores y permite reutilizar clases sin duplicar lógica.