from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html

from ..models.stockModel import Stock


@admin.register(Stock)
class StockAdmin(admin.ModelAdmin):

    list_display = ["color_tag", "product_link",  "qty"]

    raw_id_fields = ["product"]

    @admin.display(description="Product")
    def product_link(self, obj):

        url = reverse(
            "admin:product_product_change",
            args=[obj.product.id]
        )

        return format_html(
            '<a href="{}" style="color:#2563eb; text-decoration:none; font-weight:500;">{} →</a>',
            url,
            obj.product.title
        )

    @admin.display(description="Color")
    def color_tag(self, obj):

        return format_html(
            '''
            <span style="
                display:inline-flex;
                align-items:center;
                gap:7px;
            ">
                <span style="
                    width:16px;
                    height:16px;
                    border-radius:50%;
                    background-color:{};
                    border:1px solid #ccc;
                    display:inline-block;
                "></span>

                <span>{}</span>
            </span>
            ''',
            obj.color,
            obj.color
        )