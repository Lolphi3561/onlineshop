import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.files
from anvil.files import data_files
import anvil.server
import sqlite3

# This is a server module. It runs on the Anvil server,
# rather than in the user's browser.
#
# To allow anvil.server.call() to call functions here, we mark
# them with @anvil.server.callable.
# Here is an example - you can replace it with your own:
#
# @anvil.server.callable
# def say_hello(name):
#   print("Hello, " + name + "!")
#   return 42
#

@anvil.server.callable
def umsatz_pro_monat():
  conn = sqlite3.connect(data_files["onlineshop.db"])
  cursor = conn.cursor()

  cursor.execute("""
    SELECT 
        strftime('%Y-%m', bestelldatum),
        SUM(ges_preis)
    FROM Bestellung
    WHERE status = 1
    GROUP BY strftime('%Y-%m', bestelldatum)
    ORDER BY strftime('%Y-%m', bestelldatum)
    """)

  rows = cursor.fetchall()
  conn.close()

  return rows

@anvil.server.callable
def bestellung_pro_kunde():
  conn = sqlite3.connect(data_files["onlineshop.db"])
  cursor = conn.cursor()

  cursor.execute("""
  SELECT 
      k.name AS kunde,
      COUNT(b.bestellung_id) AS anzahl_bestellungen
  FROM Kunde k
  LEFT JOIN Bestellung b 
  ON k.kunden_id = b.kunden_id
  GROUP BY k.kunden_id
  ORDER BY kunde ASC;
  """)

  rows = cursor.fetchall()
  conn.close()

  return rows

@anvil.server.callable
def top_produkte():
  conn = sqlite3.connect(data_files["onlineshop.db"])
  cursor = conn.cursor()

  cursor.execute("""
  SELECT 
      p.name AS produkt,
      SUM(bp.menge) AS verkaufte_menge
  FROM Produkt p
  JOIN Bestellposition bp 
  ON p.produkt_id = bp.produkt_id
  JOIN Bestellung b 
  ON b.bestellung_id = bp.bestellung_id
  WHERE b.status = 1
  GROUP BY p.produkt_id
  ORDER BY verkaufte_menge DESC;
  """)

  rows = cursor.fetchall()
  conn.close()

  return rows

@anvil.server.callable
def bestellposition_details():
  with sqlite3.connect(data_files["onlineshop.db"]) as conn:
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    rows = cursor.execute("""
      SELECT 
          k.name as column_kundenname,
          p.name as column_produktname,
          bp.menge as column_menge,
          printf('%.2f', bp.einzelpreis) as column_einzelpreis,
          strftime('%d.%m.%Y', b.bestelldatum) as column_datum
      FROM Bestellposition bp
      JOIN Bestellung b 
          ON bp.bestellung_id = b.bestellung_id
      JOIN Kunde k 
          ON b.kunden_id = k.kunden_id
      JOIN Produkt p 
          ON bp.produkt_id = p.produkt_id
      ORDER BY b.bestelldatum;
      """).fetchall()

  return [dict(row) for row in rows]
  
@anvil.server.callable
def zahlungsarten_details():
  conn = sqlite3.connect(data_files["onlineshop.db"])
  cursor = conn.cursor()

  cursor.execute("""
    SELECT 
        zahlungsart,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM Zahlung), 2) AS prozent
    FROM Zahlung
    GROUP BY zahlungsart
    ORDER BY prozent DESC;
  """)

  rows = cursor.fetchall()
  conn.close()

  return rows

@anvil.server.callable
def lagerbestand_produkte():
  conn = sqlite3.connect(data_files["onlineshop.db"])
  cursor = conn.cursor()

  cursor.execute("""
    SELECT 
        name,
        lagerbestand
    FROM Produkt
    ORDER BY lagerbestand ASC;
  """)

  rows = cursor.fetchall()
  conn.close()

  return rows