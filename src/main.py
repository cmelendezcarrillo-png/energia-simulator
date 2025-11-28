from src.controller.simulador_controller import SimuladorController
from src.view.interfaz_flet import InterfazFlet

def main():
    controller = SimuladorController()
    app = InterfazFlet(controller)
    app.run()

if __name__ == "__main__":
    main()
