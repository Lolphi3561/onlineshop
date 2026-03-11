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
    
    self.change_werte_graf()
    
  
  def change_werte_graf(self, **event_args):
    for radio in self.column_panel_radio_buttons.get_components():
      if radio.selected:
        if radio.text == "Umsatz pro Monat":
          rows = anvil.server.call("umsatz_pro_monat")
          
        if radio.text == "Bestellung pro Kunde":
          rows = anvil.server.call("bestellung_pro_kunde")
          
        if radio.text == "Top Produkte":
          rows = anvil.server.call("top_produkte")

    x_werte = [row[0] for row in rows]
    y_werte = [row[1] for row in rows]
      
    self.werte_graf.data = [
      go.Bar(
        x=x_werte,
        y=y_werte
      )
    ]

    self.werte_graf.layout = go.Layout(
      title="Umsatz pro Monat",
      xaxis=dict(title="Monat"),
      yaxis=dict(title="Umsatz (€)"),
      template="plotly_white"
    )
    
  @handle("details_button", "click")
  def details_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('Startseite.Detailsseite')
