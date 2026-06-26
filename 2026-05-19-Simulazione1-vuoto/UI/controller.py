import flet as ft


class Controller:
    def __init__(self, view, model):
        # the view, with the graphical elements of the UI
        self._view = view
        # the model, which implements the logic of the program and holds the data
        self._model = model

    def fillDDMediaType(self):
        mediaType = self._model.getMediaTypes()
        for m in mediaType:
            self._view._ddMediaType.options.append(ft.dropdown.Option(key=str(m[0]), text=m[1]))


    def handleCreaGrafo(self, e):
        media = self._view._ddMediaType.value
        self._model.buildGraph(media)

        #per il punto 2
        self._view._ddArtist.options.clear()
        for nodo in self._model._graph.nodes():
            self._view._ddArtist.options.append(ft.dropdown.Option(key=str(nodo.ArtistId), text=nodo.Name))
        #fine per il punto 2

        if media is None:
            self._view.txt_result.controls.clear()
            self._view.txt_result.controls.append(ft.Text("Scegliere un formato multimediale!"))
            return

        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text("Grafo correttamente creato: "))
        self._view.txt_result.controls.append(ft.Text(f"Numero di nodi : {self._model.getNumNodes()}"))
        self._view.txt_result.controls.append(ft.Text(f"Numero di archi: {self._model.getNumEdges()}"))
        self._view._page.update()

        topArco = self._model.getTopArco()
        self._view.txt_result.controls.append(ft.Text(f"Top Arco : "))
        for u, v, dati in topArco:

            self._view.txt_result.controls.append(ft.Text(f"{u} -> {v} : peso : {dati["weight"]}"))
            self._view._page.update()



        bestArtista = self._model.getTopGrado()
        self._view.txt_result.controls.append(ft.Text(f"Artista con grado massimo:  "))
        for u, grado in bestArtista:
            self._view.txt_result.controls.append(ft.Text(f"{u}  : grado : {grado}"))
            self._view._page.update()




    def handleCammino(self, e):
        # 1. Lettura input dalla View
        artista_id_str = self._view._ddArtist.value
        k_str = self._view._txtK.value

        # 2. Gestione errori e validazione
        if artista_id_str is None:
            self._view.create_alert("Attenzione: seleziona un artista dal menù a tendina!")
            return

        if not k_str:
            self._view.create_alert("Attenzione: inserisci un valore per K!")
            return

        try:
            K = int(k_str)
        except ValueError:
            self._view.create_alert("Attenzione: K deve essere un numero intero valido!")
            return

        # 3. Pulisco i risultati vecchi
        self._view.txt_result.controls.clear()

        # 4. Chiamo il Model
        artista_id = int(artista_id_str)
        path, total_weight = self._model.getCammino(artista_id, K)

        # 5. Stampo i risultati
        if not path:
            self._view.txt_result.controls.append(
                ft.Text(f"Nessun cammino trovato di lunghezza {K} a partire dall'artista selezionato.", color="red")
            )
        else:
            self._view.txt_result.controls.append(
                ft.Text(f"Cammino di lunghezza K={K} trovato! (Peso totale: {total_weight})", weight=ft.FontWeight.BOLD,
                        color="green")
            )

            # Stampo il cammino arco per arco
            for i in range(len(path) - 1):
                nodo_corrente = path[i]
                nodo_successivo = path[i + 1]
                peso_arco = self._model._graph[nodo_corrente][nodo_successivo]['weight']

                self._view.txt_result.controls.append(
                    ft.Text(f"{nodo_corrente.Name} --> {nodo_successivo.Name} (peso: {peso_arco})")
                )

        self._view.update_page()