# UI
# MainCoder: Erik

import pygame as pg

class uiElement():
    def __init__(self,
                 name: str = "uiElement",
                 height = 100,
                 width = 200,
                 text = None,
                 action = None,
                 color = "#49B3E7",
                 border = 5,
                 borderColor = "#FFFFFF",
                 origin = None
                 ):
        self.height = height
        self.width = width
        self.text = text
        self.action = action
        self.color = color
        self.border = border
        self.borderColor = borderColor
        self.origin = origin
        self.name = name