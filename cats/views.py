import json
import urllib.request
from django.shortcuts import render, redirect
from .models import CatFact


def home(request):
    # Página inicial com botões
    message = request.GET.get("msg")
    return render(request, "cats/home.html", {"message": message})


def fetch_fact(request):
    # Busca um fato curioso aleatório de gatos na API e salva no banco :)
    url = "https://catfact.ninja/fact"

    # Algumas APIs bloqueiam requisições sem User-Agent,precisei perquisar para realizar a adição
    request_api = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    with urllib.request.urlopen(request_api, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    fact_text = data.get("fact", "").strip()
    fact_length = int(data.get("length", len(fact_text)))

    CatFact.objects.create(
        fact=fact_text,
        length=fact_length,
        source="catfact.ninja",
    )

    return redirect("/?msg=Fato+salvo+com+sucesso!")
