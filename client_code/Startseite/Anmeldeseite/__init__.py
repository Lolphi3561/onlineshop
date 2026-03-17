from ._anvil_designer import AnmeldeseiteTemplate
from anvil import *
import anvil.server
import anvil.tables as tables
import anvil.tables.query as q
from anvil.tables import app_tables


class Anmeldeseite(AnmeldeseiteTemplate):
  def __init__(self, **properties):
    # Set Form properties and Data Bindings.
    self.init_components(**properties)

    self.text_box_password.hide_text = True
    # Any code you write here will run before the form opens.

  @handle("text_box_password", "pressed_enter")
  def text_box_password_pressed_enter(self, **event_args):
    """This method is called when the user presses Enter in this text box"""
    if(self.text_box_password.text == "21435"):
      open_form('Startseite.Anmeldeseite.DatenSeite')

  @handle("button_1", "click")
  def button_1_click(self, **event_args):
    """This method is called when the button is clicked"""
    if(self.text_box_password.text == "21435"):
      open_form('Startseite.Anmeldeseite.DatenSeite')
