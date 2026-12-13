from ursina import *
from models.base.item import Item


class Document(Item):
    def __init__(self, title, body):
        self.title = title
        self.body = body 
        self.reading = False
        self.label = "document"
