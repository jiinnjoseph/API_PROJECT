from django.shortcuts import render
import requests
from django.http import JsonResponse

# Create your views here.


def hero_page(request):
    return render(request,'ui.html')



SERP_API_KEY = "68e557af04dbe526e7c21818f2f412b188f2ebde22de8be69b89c2a4ce128897"

def search_hotels(request):
    location = request.GET.get("location")
    check_in  = request.GET.get("check_in")
    check_out = request.GET.get("check_out")

    if not all([location, check_in, check_out]):
        return JsonResponse({"error": "all fields are required."}, status=400)

    query = {
        "engine": "google_hotels",
        "q": location,
        "check_in_date": check_in,
        "check_out_date": check_out,
        "currency": "INR",
        "hl": "en",
        "gl": "in",
        "api_key": SERP_API_KEY,
    }

    response = requests.get("https://serpapi.com/search.json", params=query)

    if not response.ok:
        return JsonResponse({"error": "SerpApi error"}, status=502)

    data = response.json()
    hotels = data.get("properties", [])
    if not hotels and (error := data.get("error")):
        return JsonResponse({"error": error}, status=502)

    return JsonResponse(hotels, safe=False)

