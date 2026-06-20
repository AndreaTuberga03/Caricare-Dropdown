import flet as ft

class Controller:
    def __init__(self, view, model):
        self._view = view
        self._model = model
        self.list_shape = []
        self.list_year = []

    def populate_dd(self):
        """ Metodo per popolare i dropdown - shape """
        self.list_shape = self._model.list_shapes
        for shape in self.list_shape:
            self._view.dd_shape.options.append(ft.dropdown.Option(shape))

        """ Metodo per popolare i dropdown - year """
        self.list_year = self._model.list_years
        for year in self.list_year:
            self._view.dd_year.options.append(ft.dropdown.Option(year))

        self._view.update() # AGGIORNO LA VISTA

    def handle_graph(self, e):
        """ Handler per gestire creazione del grafo """
        selected_year = self._view.dd_year.value
        selected_shape = self._view.dd_shape.value

        """ CONTROLLO CHE VENGANO INSERITI I VALORI """
        if selected_year is None or selected_shape is None:
            self._view.show_alert("Inserire valori")