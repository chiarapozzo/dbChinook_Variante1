import flet as ft


class View(ft.UserControl):
    def __init__(self, page: ft.Page):
        super().__init__()
        # page stuff
        self._page = page
        self._page.title = "Lab11-Simulazione esame Variante"
        self._page.horizontal_alignment = 'CENTER'
        self._page.theme_mode = ft.ThemeMode.LIGHT
        # controller (it is not initialized. Must be initialized in the main, after the controller is created)
        self._controller = None
        # graphical elements
        self._title = None
        self.txt_result = None

    def load_interface(self):
        # title
        self._title = ft.Text("TdP-Simulazione esame Chinook - Variante", color="blue", size=24)
        self._page.controls.append(self._title)

        # ROW 1: Tendina MediaType e bottone Crea Grafo
        self._ddMediaType = ft.Dropdown(label="MediaType", width=250)
        self._controller.fillDDMediaType()  # Metodo da creare nel controller per popolare la tendina

        self._btnCreaGrafo = ft.ElevatedButton(text="Crea Grafo",
                                               on_click=self._controller.handleCreaGrafo, width=250)

        row1 = ft.Row([self._ddMediaType, self._btnCreaGrafo],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row1)

        # ROW 2: Tendina Artista, Campo di testo K e Bottone Cerca percorso
        self._ddArtist = ft.Dropdown(label="Artista", width=250)

        # NUOVO: Campo di testo per inserire l'intero K
        self._txtK = ft.TextField(label="Inserisci K (intero)", width=250)

        self._btnCercaPercorso = ft.ElevatedButton(text="Cerca Percorso",
                                                   on_click=self._controller.handleCammino, width=250)

        row2 = ft.Row([self._ddArtist, self._txtK, self._btnCercaPercorso],
                      alignment=ft.MainAxisAlignment.CENTER)
        self._page.controls.append(row2)

        # List View where the reply is printed
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def create_alert(self, message):
        dlg = ft.AlertDialog(title=ft.Text(message))
        self._page.dialog = dlg
        dlg.open = True
        self._page.update()

    def update_page(self):
        self._page.update()