from database.DB_connect import DBConnect
from model.Artist import Artist


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getMediaType():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct *
                    from mediatype  """

        cursor.execute(query)

        for row in cursor:
            results.append((row["MediaTypeId"], row["Name"]))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(media):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct ar.ArtistId , ar.Name 
                from artist ar, album al, track t, mediatype m 
                where ar.ArtistId = al.ArtistId and al.AlbumId = t.AlbumId and m.MediaTypeId = t.MediaTypeId 
                and m.MediaTypeId = %s
                group by ar.ArtistId  """

        cursor.execute(query, (media, ))

        for row in cursor:
            results.append(Artist(**row))

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllEdges(media):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct a1.ArtistId as id1, a2.ArtistId as id2, count(distinct i1.InvoiceId) as peso
                    from album a1, album a2, track t1, track t2, invoiceline i1, invoiceline i2 
                    where a1.AlbumId = t1.AlbumId and a2.AlbumId = t2.AlbumId 
                    and a1.ArtistId > a2.ArtistId 
                    and t1.TrackId = i1.TrackId and t2.TrackId = i2.TrackId
                    and t1.MediaTypeId = %s and t2.MediaTypeId = %s
                    and i1.InvoiceId = i2.InvoiceId 
                    group by id1, id2 """

        cursor.execute(query, (media, media))

        for row in cursor:
            results.append((row["id1"], row["id2"], row["peso"]))

        cursor.close()
        conn.close()
        return results
