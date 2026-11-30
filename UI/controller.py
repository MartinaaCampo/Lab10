import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        soglia_str=self._view.importo_medio_minimo.value
        if soglia_str is None or soglia_str.strip() == "":
            self._view.show_alert("inserisci un valore")
            return
        try:
            soglia = float(soglia_str.replace(",", "."))
        except ValueError:
            self._view.show_alert("Inserisci un numero valido.")
            return

        if soglia < 0:
            self._view.show_alert("Inserisci un importo maggiore o uguale a 0.")
            return
        self._model.costruisci_grafo(soglia)
        lista=self._view.lista_visualizzazione
        lista.controls.clear()
        lista.controls.append(ft.Text(f"Numero di filiali:{self._model.get_num_nodes()}"))
        lista.controls.append(ft.Text(f"Numero di collegamenti:{self._model.get_num_edges()}"))
        for u, v, data in self._model.get_all_edges():
            peso = data.get("weight", 0)
            lista.controls.append(ft.Text(f"{u} <-> {v} | Importo medio: {peso:.2f}"))

        self._view.update()

