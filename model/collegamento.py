from dataclasses import dataclass





@dataclass
class Collegamento:
    id_filiale1:int
    id_filiale2: int
    importo_tot:float
    num_bonifici:int
    @property
    def importo_medio(self):
        return self.importo_tot/self.num_bonifici
    def __str__(self):
        return f"[{self.id_filiale1} -> {self.id_filiale2}]-- Importo medio per bonifico:euro {self.importo_medio}"

