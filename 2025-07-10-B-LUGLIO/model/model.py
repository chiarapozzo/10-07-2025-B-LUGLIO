import networkx as nx

from database.DAO import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._nodes = []
        self._idMap = {}

    def getDateRange(self):
        return DAO.getDateRange()
    def getCategories(self):
        return DAO.getCategories()

    def buildGraph(self, category, date1, date2,):
        self._graph.clear()
        self._nodes = DAO.getAllNodes(category)

        for n in self._nodes:
            self._idMap[n.product_id] = n
        self._graph.add_nodes_from(self._nodes)

        statistiche_prod = DAO.getStatistiche_prodotti(category, date1, date2)

        #adesso prendo solo le chiavi del dizionario creato nel DAO
        prod_venduti = list(statistiche_prod.keys())

        for i in range(len(prod_venduti)):
            for j in range(i + 1 , len(prod_venduti)):
                p1_id = prod_venduti[i]
                p2_id = prod_venduti[j]



                v1 = statistiche_prod[p1_id]['qta']
                v2 = statistiche_prod[p2_id]['qta']

                q1 = statistiche_prod[p1_id]['qta']
                q2 = statistiche_prod[p2_id]['qta']

                peso = int(q1) + int(q2)

                p1 = self._idMap[p1_id]
                p2 = self._idMap[p2_id]

                if v1 < v2:
                    self._graph.add_edge(p1, p2, weight=peso)
                elif v2 < v1:
                    self._graph.add_edge(p2, p1, weight=peso)
                elif v2 == v1:
                    self._graph.add_edge(p1, p2, weight=peso)
                    self._graph.add_edge(p2, p1, weight=peso)

        # Test per scovare gli auto-anelli
        self_loops = list(nx.selfloop_edges(self._graph))
        print(f"ATTENZIONE! Trovati {len(self_loops)} archi su se stessi!")
        print(f"Prodotti venduti trovati dal DAO: {len(prod_venduti)}")


    def getNumNodes(self):
        return len(self._nodes)
    def getNumEdges(self):
        return len(self._graph.edges)

    def getBestProdotti(self):
        bestprodotti = []
        for n in self._graph.nodes:
            score = 0
            for e_out in self._graph.out_edges(n, data=True):
                score -= e_out[2]["weight"]
            for e_in in self._graph.in_edges(n, data=True):
                score += e_in[2]["weight"]

            bestprodotti.append((n, score))

        bestprodotti.sort(reverse=True, key=lambda x: x[1])
        return bestprodotti[0:5]


