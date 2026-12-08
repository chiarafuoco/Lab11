from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def read_all_stazioni():  # metodo che mi legge dal database la tabella stazione, mostrando tramite la select tutti i suoi attributi
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute(
                    "SELECT * FROM stazione ORDER BY id")
                result = []
                for row in cursor:
                    stazione = Stazione(**row)
                    result.append(stazione)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()




    @staticmethod #metodo che mi restituisce tramite la query tutte le tratte
    def read_tratte():
        conn = DBConnect.get_connection()
        try:
            cursor = conn.cursor(dictionary=True)
            try:
                cursor.execute(
                    "SELECT * FROM tratta")

                result = []
                for row in cursor:
                    tratta = Tratta(**row)
                    result.append(tratta)
                return result
            finally:
                cursor.close()
        finally:
            conn.close()


