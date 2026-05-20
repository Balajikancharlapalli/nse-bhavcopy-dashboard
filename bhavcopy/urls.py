from django.urls import path

from .views import (
    home,
    ingest_bhavcopy,
    list_bhavcopy,
    list_symbols,
)

urlpatterns = [

    # Home Dashboard
    path(
        "",
        home,
        name="home"
    ),

    # Bhavcopy Listing API
    path(
        "bhavcopy/",
        list_bhavcopy,
        name="bhavcopy"
    ),

    # Bhavcopy Ingestion API
    path(
        "bhavcopy/ingest/",
        ingest_bhavcopy,
        name="ingest"
    ),

    # Symbols API
    path(
        "symbols/",
        list_symbols,
        name="symbols"
    ),
]