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

    self.label_titel.text = titel

    if(titel == "Lagerbestand"):
      self.plot_befuellen(titel)
    # Any code you write here will run before the form opens.

  @handle("button_zurueck", "click")
  def button_zurueck_click(self, **event_args):
    """This method is called when the button is clicked"""
    open_form('Startseite.Anmeldeseite.DatenSeite')

  def plot_befuellen(self, titel, **event_args):
    rows = []
    rows = anvil.server.call("lagerbestand_produkte")

    farben = [
      "#FF97FF", "#FECB52", "#636EFA", "#EF553B", "#00CC96", 
      "#AB63FA", "#FFA15A", "#19D3F3", "#FF6692", "#B6E880"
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
