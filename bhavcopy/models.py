from django.db import models


class BhavcopyRecord(models.Model):

    symbol = models.CharField(max_length=50)

    series = models.CharField(max_length=10)

    open_price = models.DecimalField(max_digits=12, decimal_places=2)

    high_price = models.DecimalField(max_digits=12, decimal_places=2)

    low_price = models.DecimalField(max_digits=12, decimal_places=2)

    close_price = models.DecimalField(max_digits=12, decimal_places=2)

    trade_date = models.DateField()

    class Meta:
        unique_together = ("symbol", "trade_date")