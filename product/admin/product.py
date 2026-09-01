from django.contrib import admin
from ..models.productModel import Product
from django.utils.html import format_html
from django.urls import reverse
from django.db.models import F

# actions for chnage status 
@admin.action(description="change status into published")
def publishedStatus (a , request , queryset):
    queryset.update(status = Product.Status.PUBLISHED)

@admin.action(description="change status into rejected")
def rejectedStatus (a , request , queryset):
    queryset.update(status = Product.Status.REJECTED)

@admin.action(description="change status into draft")
def draftStatus (a , request , queryset):
    queryset.update(status = Product.Status.DRAFT)

@admin.action(description="soft delete")
def softDelete (a , request , queryset):
    queryset.update(status = Product.Status.ARCHIVED)


# actions for discount 
@admin.action(description="add 10 percent discount")
def addTenPerDiscount (a , request , queryset):
    queryset.update(discount = F("discount") + 10)

@admin.action(description="removes 10 percent discount")
def removeTenPerDiscount (a , request , queryset):
    queryset.update(discount = F("discount") - 10)

@admin.action(description="Remove discount")
def remove_discount(modeladmin, request, queryset):
    queryset.update(discount=0)


# admin 
@admin.register(Product)
class ProductAdmin (admin.ModelAdmin):
    list_display = ['title', "owner_link" , "price" ,"discount" , "final_price", "status_tag"]
    list_editable = ['discount']
    search_fields = ['owner__username' , "title" , "description"]
    list_filter = ['status' , "created_at"]
    date_hierarchy = 'updated_at'
    ordering = ["-created_at"]
    list_per_page = 10 
    raw_id_fields = ['owner']

    actions = [
        publishedStatus, 
        rejectedStatus,
        draftStatus, 
        softDelete,
        remove_discount, 
        addTenPerDiscount, 
        removeTenPerDiscount
    ]

    @admin.display(description="Owner Profile")
    def owner_link(self, obj):
        url = reverse("admin:auth_user_change", args=[obj.owner.id])

        return format_html(
            '''
                <a href="{}"
                style="
                    color: #2563eb;
                    text-decoration: none;
                    font-weight: 500;
                "
                onmouseover="this.style.textDecoration='underline'"
                onmouseout="this.style.textDecoration='none'">
                    {}
                </a>
            ''',
            url,
            obj.owner.username
        )


    @admin.display(description="Status")
    def status_tag(self, obj):

        colors = {
            Product.Status.PUBLISHED: "#16a34a",
            Product.Status.REJECTED: "#f59e0b",
            Product.Status.ARCHIVED: "#ef4444",
            Product.Status.DRAFT: "#6b7280",
        }

        color = colors.get(obj.status, "#6b7280")

        return format_html(
            """
            <div style="
                display: inline-flex;
                align-items: center;
                gap: 6px;
                padding: 4px 9px;
                border-radius: 999px;
                background: {}15;
                color: {};
                font-size: 12px;
                font-weight: 600;
            ">
                <span style="
                    width: 7px;
                    height: 7px;
                    border-radius: 50%;
                    background: {};
                "></span>
                {}
            </div>
            """,
            color,
            color,
            color,
            obj.get_status_display(),
        )