import json
import os

from django.conf import settings
from django.shortcuts import render


def inicio(request):
	return render(request, "curiosidades/inicio.html")


def nosotros(request):
	return render(request, "curiosidades/nosotros.html")


def contacto(request):
    return render(request, 'curiosidades/contacto.html')


def catalogo(request):
  # Ruta correcta apuntando a curiosidades/data/datos.json
  json_path = os.path.join(settings.BASE_DIR, "curiosidades", "data", "datos.json")

  with open(json_path, "r", encoding="utf-8") as file:
    datos = json.load(file)

  # Tomamos los 25 elementos
  datos_25 = datos[:25]

  return render(request, "curiosidades/catalogo.html", {"datos": datos_25})
