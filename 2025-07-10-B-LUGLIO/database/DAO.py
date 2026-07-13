from database.DB_connect import DBConnect
from model.Product import Product


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getDateRange():

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = "SELECT distinct (order_date) from orders o order by order_date"

        cursor.execute(query)

        for row in cursor:
            results.append(row["order_date"])

        first = results[0]
        last = results[-1]

        cursor.close()
        conn.close()
        return first, last

    @staticmethod
    def getCategories():

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct category_name 
                    from categories  """

        cursor.execute(query)

        for row in cursor:
            results.append(row["category_name"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(category):

        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct p.*
                from products p , categories c 
                where p.category_id = c.category_id 
                and c.category_name = %s"""


        cursor.execute(query, (category,))

        for row in cursor:
            results.append(Product(**row))
        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getStatistiche_prodotti(category, date1, date2):

        conn = DBConnect.get_connection()

        results = {}

        cursor = conn.cursor(dictionary=True)
        query = """select p.product_id, SUM(oi.quantity) as qta, COUNT( oi.order_id) as num_vendite
                            from order_items oi , orders o , products p, categories c
                            where o.order_id = oi.order_id
                            and p.product_id = oi.product_id 
                            and p.category_id = c.category_id
                            and c.category_name = %s
                            and o.order_date >= %s 
                            and o.order_date <= %s
                            group by p.product_id """

        cursor.execute(query, (category, date1, date2))

        for row in cursor:
            # Ora salvo un dizionario, non una lista!
            results[row["product_id"]] = {
                "qta": row["qta"],
                "num_vendite": row["num_vendite"]
            }
        cursor.close()
        conn.close()
        return results
