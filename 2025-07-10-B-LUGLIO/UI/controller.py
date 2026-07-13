import datetime

import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDCategories(self):
        categories = self._model.getCategories()
        for c in categories:
            self._view._ddcategory.options.append(ft.dropdown.Option(c))
        self._view._page.update()

    def handleCreaGrafo(self, e):
        categories = self._view._ddcategory.value
        date1 = self._view._dp1.value
        date2 = self._view._dp2.value

        if categories is None or date1 is None or date2 is None:
            self._view.create_alert("Selezionare gli anni e la categoria ")
            return

        if date1 > date2:
            self._view.create_alert("La data 1 deve eseere minore della 2 ")
            return

        self._model.buildGraph(categories, date1, date2)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato!"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi: {self._model.getNumNodes()}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.getNumEdges()}"))
        self._view._page.update()



    def handleBestProdotti(self,e):
        bestprodotti = self._model.getBestProdotti()
        self._view.txt_result.controls.append(ft.Text(f"I cinque prodotti più venduti sono:"))
        for p in bestprodotti:
            self._view.txt_result.controls.append(ft.Text(f"{p[0].product_name} with score {p[1]}"))
        self._view.update_page()

    def handleCercaCammino(self, e):
        pass



    def setDates(self):
        first, last = self._model.getDateRange()

        self._view._dp1.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp1.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp1.current_date = datetime.date(first.year, first.month, first.day)

        self._view._dp2.first_date = datetime.date(first.year, first.month, first.day)
        self._view._dp2.last_date = datetime.date(last.year, last.month, last.day)
        self._view._dp2.current_date = datetime.date(last.year, last.month, last.day)
