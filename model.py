from UI.controller import Controller
from database.dao import DAO
import networkx as nx
from geopy import distance

class Model:
    def __init__(self):
        self.list_shapes = [] # CREO LA LISTA
        self.load_shapes() # CHIAMO LA FUNZIONE PER CARICARE LA LISTA
        self.list_years = []
        self.load_years()

    def load_shapes(self):
        """ Metodo per popolare il dd delle forme """
        self.list_shapes = DAO.get_all_shapes()

    def load_years(self):
        """ Metodo per popolare il dd delle forme """
        self.list_years = DAO.get_all_years()