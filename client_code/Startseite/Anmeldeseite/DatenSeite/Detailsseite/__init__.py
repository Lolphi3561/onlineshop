from ._anvil_designer import DetailsseiteTemplate
from anvil import *
import plotly.graph_objects as go
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class Detailsseite(DetailsseiteTemplate):
  def __init__(self, titel, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    self.label_titel.text = f"{titel}:"

    if(titel == "Lagerbestand"):
      self.data_grid_bestellungen.visible = False
      self.zahlungs_graf.visible = False
      self.lager_graf_befuellen(titel)

    if(titel == "Bestellungen"):
      self.zahlungs_graf.visible = False
      self.lager_graf.visible = False
      werte = anvil.server.call("bestellposition_details")
      self.repeating_panel_bestellungen.items = werte
      
    if(titel == "Zahlungsarten"):
      self.data_grid_bestellungen.visible = False
      self.lager_graf.visible = False
      self.zahlungs_graf_befuellen()
    # Any code you write here will run before the form opens.

  @handle("button_zurueck", "click")
  def button_zurueck_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('Startseite.Anmeldeseite.DatenSeite')

  def zahlungs_graf_befuellen(self):
    rows = anvil.server.call("zahlungsarten_details")

    zahlungsart = [row[0] for row in rows]
    prozent = [row[1] for row in rows]

    self.zahlungs_graf.data = [
      go.Pie(
        labels=zahlungsart,
        values=prozent,
        hole= .5
      )
    ]

    self.lager_graf.layout = go.Layout(
      title="Lagerbestand Verteilung",
      template="plotly_white"
    )
  
  def lager_graf_befuellen(self, titel, **event_args):
    rows = []
    rows = anvil.server.call("lagerbestand_produkte")

    farben = [
      "#FECB52", "#636EFA", "#EF553B", "#00CC96", 
      "#AB63FA", "#FFA15A", "#19D3F3", "#B6E880"
    ]
    
    x_werte = [row[0] for row in rows]
    y_werte = [row[1] for row in rows]

    self.lager_graf.data = [
      go.Bar(
        x=x_werte,
        y=y_werte,
        marker=dict(color=farben)
      )
    ]

    self.lager_graf.layout = go.Layout(
      title=titel,
      template="plotly_white"
    )
