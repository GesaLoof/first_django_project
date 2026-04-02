from django.shortcuts import redirect, render
from django.http import JsonResponse,Http404
import json
from .dummy_data import gadgets, manufacturers
from django.utils.text import slugify
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.views import View
from django.utils.decorators import method_decorator
from django.views.generic.base import RedirectView


# Create your views here.
def start_page_view(request):
    return render(request,'tech_gadgets/startpage.html', {'gadget_list': gadgets})


class RediredtToGadgetView(RedirectView):
    pattern_name = 'gadget_slug_url'

    def get_redirect_url(self, *args, **kwargs):
        slug = slugify(gadgets[kwargs.get('gadget_id', 0)]['name'])
        new_kwargs = {'gadget_id_slug': slug}
        return super().get_redirect_url(*args, **new_kwargs)
    

@method_decorator(csrf_exempt, name='dispatch')
class GadgetView(View):
    def get(self, request, gadget_id_slug=None):
        if gadget_id_slug is None:
            return JsonResponse({'results': gadgets}, safe=False)
        gadget_match = None
        for gadget in gadgets:
            if slugify(gadget["name"]) == gadget_id_slug:
                gadget_match = gadget
        if gadget_match:
            return JsonResponse(gadget_match)
        else:
            raise Http404()
    
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            print(f'received data:{data}')
            return JsonResponse({'reponse': 'looking gooood'})
        except:
            return JsonResponse({'reponse': 'this is not working'})

class RediredtToManufacturerView(RedirectView):
    pattern_name = 'manufacturer_slug_url'

    def get_redirect_url(self, *args, **kwargs):
        slug = slugify(manufacturers[kwargs.get('man_id', 0)]['name'])
        new_kwargs = {'man_id_slug': slug}
        return super().get_redirect_url(*args, **new_kwargs)
    

@method_decorator(csrf_exempt, name='dispatch')
class ManufacturerView(View):
    def get(self, request, man_id_slug=None):
        if man_id_slug is None:
            return JsonResponse({'results': manufacturers}, safe=False)
        man_match = None
        for manufacturer in manufacturers:
            if slugify(manufacturer["name"]) == man_id_slug:
                man_match = manufacturer
        if man_match:
            return JsonResponse(man_match)
        else:
            raise Http404()
    
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            print(f'received data:{data}')
            return JsonResponse({'reponse': 'manufacturer post --> looking gooood'})
        except:
            return JsonResponse({'reponse': 'this manufacturer post is not working'})
