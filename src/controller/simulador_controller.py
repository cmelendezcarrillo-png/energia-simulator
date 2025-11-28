from src.model.particula import Bola

class SimuladorController:
    def __init__(self):
        self.bola = Bola()

    def paso_simulacion(self, dt=0.1):
        self.bola.actualizar(dt)
        return self.bola.get_energia_cinetica()
