class Sensor:
    """
    Representa un sensor genérico del sistema de telemetría.

    Esta clase sirve como base para todos los sensores del proyecto,
    como temperatura, velocidad, GPS y voltaje.
    
    """
    def __init__(self, 
                 id: int, 
                 name: str, 
                 unit: str, 
                 last_reading: float, 
                 measurement_range: tuple[float, float], 
                 resolution: float,
                 error: float, 
                 status: str) -> None:

        self.id = id
        self.name = name
        self.unit = unit
        self.last_reading = last_reading
        self.minimum, self.maximum = measurement_range
        self.resolution = resolution
        self.error = error
        self.status = status
        

    def connect(self) -> None:
        """ Define el estado del sensor como conectado """
        self.status = "Conectado"       
    
    def disconnect(self) -> None:
        """ Define el estado del sensor como desconectado """
        self.status = "Desconectado"
    
    def read(self) -> float:
        """ Realiza una lectura """
        return self.last_reading

    def validate(self) -> bool:
        """ Valida la correcta lectura """ 
        return self.minimum <= self.last_reading <= self.maximum

    def get_status(self) -> str:
        """ Devuelve el estado de conexion
            Conectado o desconectado
        """
        return self.status
