import flet as ft

class InterfazFlet:
    def __init__(self, controller):
        self.controller = controller

    def _main(self, page: ft.Page):
        page.title = "Simulador de Energía"
        self.label_energia = ft.Text("Energía cinética: 0 J")

        def on_click(e):
            energia = self.controller.paso_simulacion()
            self.label_energia.value = f"Energía cinética: {energia:.2f} J"
            page.update()

        boton = ft.ElevatedButton("Avanzar simulación", on_click=on_click)

        page.add(self.label_energia, boton)

    def run(self):
        print("Iniciando Flet...")
        ft.app(target=self._main)

