from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.pagination import PageNumberPagination

from .models import BhavcopyRecord
from .serializers import BhavcopyRecordSerializer
from .services import BhavcopyService


# ---------------- HOME PAGE ----------------

def home(request):

    total_records = BhavcopyRecord.objects.count()

    total_symbols = (
        BhavcopyRecord.objects
        .exclude(symbol=" ")
        .values("symbol")
        .distinct()
        .count()
    )

    return render(
        request,
        "home.html",
        {
            "total_records": total_records,
            "total_symbols": total_symbols,
        }
    )


# ---------------- INGEST API ----------------

@api_view(["GET", "POST"])
def ingest_bhavcopy(request):

    BhavcopyService.ingest_last_7_days()

    return Response({
        "message": "Bhavcopy data ingested successfully"
    })


# ---------------- RECORDS API ----------------

@api_view(["GET"])
def list_bhavcopy(request):

    queryset = (
        BhavcopyRecord.objects
        .exclude(symbol=" ")
        .order_by("-trade_date")
    )

    # Symbol Filter
    symbol = request.GET.get("symbol")

    if symbol:

        queryset = queryset.filter(
            symbol__iexact=symbol.strip()
        )

    # From Date
    from_date = request.GET.get("from_date")

    if from_date:

        queryset = queryset.filter(
            trade_date__gte=from_date
        )

    # To Date
    to_date = request.GET.get("to_date")

    if to_date:

        queryset = queryset.filter(
            trade_date__lte=to_date
        )

    paginator = PageNumberPagination()

    paginator.page_size = 20

    result_page = paginator.paginate_queryset(
        queryset,
        request
    )

    serializer = BhavcopyRecordSerializer(
        result_page,
        many=True
    )

    return paginator.get_paginated_response(
        serializer.data
    )

# ---------------- SYMBOLS API ----------------

@api_view(["GET"])
def list_symbols(request):

    symbols = (
        BhavcopyRecord.objects
        .exclude(symbol=" ")
        .values_list("symbol", flat=True)
        .distinct()
    )

    return Response({
        "symbols": list(symbols)
    })