from django.shortcuts import render
from django.http import HttpResponse

def whoami(request):
    content = """台北商業大學

五專資管科

11256037

何致緹"""
    return HttpResponse(content, content_type="text/plain; charset=utf-8")
