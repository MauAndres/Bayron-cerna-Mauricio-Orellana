
from django.views.generic import ListView
from vehicles.models import Vehicle
from .models import Brand, Category

class BrowseView(ListView):
    template_name = "catalog/browse.html"
    context_object_name = "vehicles"
    paginate_by = 9

    def get_queryset(self):
        qs = Vehicle.objects.all()
        brand = self.request.GET.get("brand")
        category = self.request.GET.get("category")
        year = self.request.GET.get("year")
        if brand:
            qs = qs.filter(profile__brand_id=brand)
        if category:
            qs = qs.filter(profile__category_id=category)
        if year:
            qs = qs.filter(year=year)
        return qs.select_related()

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["brands"] = Brand.objects.order_by("name")
        ctx["categories"] = Category.objects.order_by("name")
        ctx["selected_brand"] = self.request.GET.get("brand") or ""
        ctx["selected_category"] = self.request.GET.get("category") or ""
        ctx["selected_year"] = self.request.GET.get("year") or ""
        return ctx
