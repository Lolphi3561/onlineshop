from ._anvil_designer import StartseiteTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

class Startseite(StartseiteTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.    
    self.radio_button_ums_pro_monat.selected = True

    self.werte_graf.data = [
      go.Scatter(
        x = [1, 2, 3],
        y = [3, 1, 6],
        marker = dict(
          color= 'rgb(16, 32, 77)'
        )
      ),
      go.Bar(
        x = [1, 2, 3],
        y = [3, 1, 6],
        name = 'Bar Chart Example'
      )
    ]
    self.change_werte_graf()
    
  
  def change_werte_graf(self, **event_args):
      for radio in self.column_panel_radio_buttons.get_components():
        if radio.selected:
          if radio.text == "Umsatz pro Monat":
            sql = """SELECT 
                      strftime('%Y-%m', b.bestelldatum) AS monat,
                      SUM(bp.menge * bp.einzelpreis) AS umsatz
                      FROM Bestellung b
                      JOIN Bestellposition bp ON b.bestellung_id = bp.bestellung_id
                      WHERE b.status = 1
                      GROUP BY monat
                      ORDER BY monat;
                  """
          if radio.text == "Bestellung pro Kunde":
            sql = """SELECT 
                      k.name AS kunde,
                      COUNT(b.bestellung_id) AS anzahl_bestellungen
                      FROM Kunde k
                      LEFT JOIN Bestellung b 
                      ON k.kunden_id = b.kunden_id
                      GROUP BY k.kunden_id
                      ORDER BY anzahl_bestellungen DESC;
                      """
          if radio.text == "Top Produkte":
            sql = """SELECT 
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
                    """
  
      return_value = anvil.server.call("query_database_dict", sql)
      for d in return_value:
        x_werte = d['monat']
        y_werte = d['umsatz']
        
      self.werte_graf.data = [
        go.Bar(
          x = x_werte,
          y = y_werte,
          name = 'Umsatz pro Monat'
        )
      ]
    
  @handle("details_button", "click")
  def details_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('Startseite.Detailsseite')
