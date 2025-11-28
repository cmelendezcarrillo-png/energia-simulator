import numpy as np

class Particula:
    def __init__(self, masa=1.0, x=0, y=0):
        self._masa = masa
        self._pos = np.array([x, y], dtype=float)
        self._vel = np.array([0, 0], dtype=float)

    def get_energia_cinetica(self):
        return 0.5 * self._masa * np.dot(self._vel, self._vel)

    def actualizar(self, dt):
        # Pensado para ser sobreescrito en subclases
        pass

class Bola(Particula):
    def __init__(self, masa=1.0, x=0, y=100):
        super().__init__(masa, x, y)
        self.g = 9.8

    def actualizar(self, dt):
        self._vel[1] += self.g * dt
        self._pos += self._vel * dt
