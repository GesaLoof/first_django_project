from django.urls import path
from .views import start_page_view, GadgetView, RediredtToGadgetView, ManufacturerView, RediredtToManufacturerView

urlpatterns = [
    path('start/', start_page_view),
    path('', RediredtToGadgetView.as_view()),
    path('gadget/', GadgetView.as_view()),
    path('gadget/<int:gadget_id>', RediredtToGadgetView.as_view()),
    path('gadget/<slug:gadget_id_slug>', GadgetView.as_view(), name = 'gadget_slug_url'),

    path('manufacturer/', ManufacturerView.as_view()),
    path('manufacturer/<int:man_id>', RediredtToManufacturerView.as_view()),
    path('manufacturer/<slug:man_id_slug>', ManufacturerView.as_view(), name = 'manufacturer_slug_url'),
]
