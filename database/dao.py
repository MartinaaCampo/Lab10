from database.DB_connect import DBConnect
from model.collegamento import Collegamento
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_all_filiali():
        conn=DBConnect.get_connection()
        cursor=conn.cursor(dictionary=True)
        query=""" SELECT * FROM filiale ORDER BY id"""
        cursor.execute(query)
        result=[]
        for row in cursor:
            result.append(Filiale(**row))  # oppure Filiale(row["id"], ...)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def connessioni ():
        conn = DBConnect.get_connection()
        cursor = conn.cursor(dictionary=True)
        query = """ SELECT LEAST(id_filiale_origine,id_filiale_destinazione)as id_filiale1,
                    GREATEST(id_filiale_origine,id_filiale_destinazione)as id_filiale2,
                    SUM(importo) as tot_importo,
                    COUNT(*) as tot_bonifici
                    FROM bonifico
                    WHERE id_filiale_origine <>id_filiale_destinazione 
                    GROUP BY id_filiale1 ,id_filiale2 """
        cursor.execute(query)
        result = []
        for row in cursor:
            id_filiale1 = row["id_filiale1"]
            id_filiale2 = row["id_filiale2"]
            importo_tot=row["tot_importo"]
            num_bonifici=row["tot_bonifici"]
            c = Collegamento(id_filiale1, id_filiale2, importo_tot, num_bonifici)
            result.append(c)

        return result
