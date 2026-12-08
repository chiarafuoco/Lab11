import networkx as nx
from database.dao import DAO
from model.tratta import Tratta


class Model:
    def __init__(self):
        self.all_stazioni = None
        self.G = nx.Graph()

        self._nodes= None #inizializzo a none
        self.get_nodes() #all'inizio sarà una lista vuota

        self._edges= None
        self.get_edges()


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO

        self.all_stazioni = DAO.read_all_stazioni() #leggo dalla funzione creata nel dao (che interroga il database) tutte le stazioni esistenti
        self.G = nx.Graph()  # creo il grafo, resettandolo ogni volta
        self.get_edges()  # mi assicuro di avere tutte le tratte aggiornate

        for tratta in self._edges: # ciclo sulle tratte e aggiungo al grafo solo quelle attive fino all'anno scelto
            if tratta.anno <= year:
                u = self.all_stazioni[tratta.id_stazione1-1] #metto -1 perchè gli id nel database partono da 1 e assumo che siano ordinati
                v = self.all_stazioni[tratta.id_stazione2-1]

                self.G.add_node(u)  # aggiungo nodo nel grafo
                self.G.add_node(v)  # aggiungo nodo nel grafo

                self.G.add_edge(u, v) #creo un arco tra le due stazioni

    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        self._nodes= list(self.G.nodes) #converto in una lista
        return self._nodes

    def get_edges(self):
        """
        Restituisce la lista delle tratte presenti nel grafo.
        :return: lista delle tratte presenti nel grafo.
        """
        self._edges= DAO.read_tratte()


    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        grado = self.G.degree(node) #essendo un arco non orientato posso usarlo per contare
        #quanti archi sono collegati a quel nodo
        return grado


    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        num_componenti = nx.number_connected_components(self.G) #numero di "isole"
        return num_componenti

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        #METODO 1 (usando networkX)
        #grafo_raggiungibili = nx.dfs_tree(self.G, start) #crea un albero di visita in profondità partendo da start
        #stazioni_raggiungibili = list(grafo_raggiungibili.nodes)
        #stazioni_raggiungibili.remove(start) #tolgo il nodo di partenza

        #METODO 2 CON ALGORITMO RICORSIVO DFS
        stazioni_raggiungibili = set()  # insieme delle stazioni raggiungibili, uso il set per evitare automaticamente i duplicati

        #funzione ricorsiva
        def ricorsione(nodo):
            stazioni_raggiungibili.add(nodo) #aggiungo la stazione (nodo) alla lista di stazioni visitate(raggiungibili)

            for vicino in self.G.neighbors(nodo): #itero su ogni vicino del nodo corrente
                if vicino not in stazioni_raggiungibili:
                    ricorsione(vicino)

        ricorsione(start) #inizia la ricorsione dalla stazione scelta dall'utente

        stazioni_raggiungibili.remove(start) #rimuovo start che era stato aggiunto precedentemente dalla ricorsione
        return stazioni_raggiungibili


