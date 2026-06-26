import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._nodes = []
        self._graph = nx.Graph()
        self._idMap = {}
        pass

    def getMediaTypes(self):
        return DAO.getMediaType()


    def buildGraph(self, media):
        self._graph = nx.Graph()
        self._nodes = DAO.getAllNodes(media)
        for n in self._nodes:
            self._idMap[n.ArtistId] = n
        self._graph.add_nodes_from(self._nodes)

        archi = DAO.getAllEdges(media)

        for a1, a2, peso in archi:

            nodo_a = self._idMap[a1]
            nodo_b = self._idMap[a2]

            peso_int = int(peso)
            self._graph.add_edge(nodo_a, nodo_b, weight=peso_int)



    def getNumNodes(self):
        return len(self._graph.nodes)

    def getNumEdges(self):
        return len(self._graph.edges)

    def getTopArco(self):
        archi = sorted(self._graph.edges(data=True), key=lambda x: x[2]["weight"], reverse=True)[:1]
        return archi

    def getTopGrado(self):
        # self._graph.degree restituisce tuple (nodo, grado). Ordino in base al grado (x[1])
        top_nodo = sorted(self._graph.degree, key=lambda x: x[1], reverse=True)[:1]
        return top_nodo


    #per il punto 2
    def getCammino(self, id_partenza, K):
        self.bestPath = []
        self.bestWeight = 0

        # Recupero il nodo di partenza dalla mappa
        if id_partenza not in self._idMap:
            return None, 0

        nodo_partenza = self._idMap[id_partenza]

        # Avvio la ricorsione
        parziale = [nodo_partenza]
        self._ricorsione(nodo_partenza, parziale, 0, K)

        return self.bestPath, self.bestWeight

    def _ricorsione(self, nodo_corrente, parziale, peso_parziale, K):
        # Caso base: la lista ha K+1 nodi (ovvero K archi)
        if len(parziale) == K + 1:
            if peso_parziale > self.bestWeight:
                self.bestWeight = peso_parziale
                self.bestPath = list(parziale)  # Copia profonda!
            return

        # Continuo a esplorare
        for vicino in self._graph.neighbors(nodo_corrente):
            if vicino not in parziale:
                peso_arco = self._graph[nodo_corrente][vicino]['weight']

                parziale.append(vicino)
                self._ricorsione(vicino, parziale, peso_parziale + peso_arco, K)
                parziale.pop()