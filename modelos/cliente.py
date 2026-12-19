class Cliente:
    def __init__(self, cedula: str, nombre: str, telefono: str = "", correo: str = ""):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono
        self.correo = correo

    def __str__(self) -> str:
        contacto = self.telefono if self.telefono else "Sin teléfono"
        return f"Cliente: {self.nombre} (ID: {self.cedula}) | {contacto}" 
