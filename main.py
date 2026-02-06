from nicegui import ui, app

@ui.page("/")
def home():
  ui.label("Succeed!")

@ui.page("/test")
def test():
  ui.label("This is working!")


import os
port = os.getenv("PORT", 8080)
ui.run(reload=False, port=8080, host="0.0.0.0", title="Test")
