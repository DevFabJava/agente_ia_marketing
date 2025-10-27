import ipywidgets as widgets
from langchain_community.chat_models import ChatGroq
import os
import getpass
topic = widgets.Text(
    description = 'Tema:',
    placeholder = 'Ex: saúde mental, alimentação saudável, prevenção, etc.',
    layout = widgets.Layout(width='500px')
)
display(topic)
w_dropdown = '250px'
platform = widgets.Dropdown(
    options = ['Instagram', 'Facebook', 'Linkedin', 'Blog', 'Email'],
    description = 'Plataforma',
    layout = widgets.Layout(width = w_dropdown)
)
display(platform)