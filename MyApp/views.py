from django.shortcuts import render
from django.views.generic import View
import json
from django.http import JsonResponse
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt

# Create your views here.

@method_decorator(csrf_exempt, name='dispatch')
class TimeView(View):
    def post(self, request):
        data = json.loads(request.body)
        hours = data.get("hours")
        minutes = hours * 60
        seconds = hours * 3600
        result = {
            "hours" : hours,
            "minutes" : minutes,
            "seconds" : seconds
        }
        return JsonResponse(result)