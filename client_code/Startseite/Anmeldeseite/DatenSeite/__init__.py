from ._anvil_designer import DatenSeiteTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables
import anvil.server

class DatenSeite(DatenSeiteTemplate):
  
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    # Any code you write here will run before the form opens.    
    self.radio_button_ums_pro_monat.selected = True

    self.uebergebener_wert = ""
        
    self.change_werte_graf()
    
  
  def change_werte_graf(self, **event_args):

    titel = ""
    rows = []

    farben = [
      "#B6E880", "#FECB52", "#636EFA", "#EF553B", 
      "#00CC96", "#AB63FA", "#FFA15A", "#19D3F3"
    ]
  
    for radio in self.column_panel_radio_buttons.get_components():
      if radio.selected:
  
        titel = radio.text
  
        if titel == "Umsatz pro Monat":
          rows = anvil.server.call("umsatz_pro_monat")
          self.uebergebener_wert = "Bestellungen"
  
        elif titel == "Bestellung pro Kunde":
          rows = anvil.server.call("bestellung_pro_kunde")
          self.uebergebener_wert = "Zahlungsarten"
  
        elif titel == "Top Produkte":
          rows = anvil.server.call("top_produkte")
          self.uebergebener_wert = "Lagerbestand"
  
    x_werte = [row[0] for row in rows]
    y_werte = [row[1] for row in rows]
  
    self.werte_graf.data = [
      go.Bar(
        x=x_werte,
        y=y_werte,
        marker=dict(color=farben)
      )
    ]
      
    self.werte_graf.layout = {"title": {"text": titel}}
    Plot.templates.default = "material_light" 
    
  @handle("details_button", "click")
  def details_button_click(self, **event_args):
    """This method is called when the button is clicked"""
    
    open_form('Startseite.Anmeldeseite.DatenSeite.Detailsseite', self.uebergebener_wert)

  @handle("radio_button_ums_pro_monat", "change")
  def radio_button_ums_pro_monat_change(self, **event_args):
    """This method is called when this radio button is selected (but not deselected)"""
    self.change_werte_graf()

  @handle("radio_button_bestellung_pro_kunde", "change")
  def radio_button_bestellung_pro_kunde_change(self, **event_args):
    """This method is called when this radio button is selected (but not deselected)"""
    self.change_werte_graf()

  @handle("radio_button_top_produkte", "change")
  def radio_button_top_produkte_change(self, **event_args):
    """This method is called when this radio button is selected (but not deselected)"""
    self.change_werte_graf()
