from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from .models import SensorData

@csrf_exempt
def receive_data(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            heart_rate = data.get("heart_rate")
            temperature = data.get("temperature")
            latitude = data.get("latitude")
            longitude = data.get("longitude")
            sos_status = data.get("sos", False)

            # Save to DB
            SensorData.objects.create(
                heart_rate=heart_rate,
                temperature=temperature,
                latitude=latitude,
                longitude=longitude,
                sos=sos_status
            )

            # Optional: handle SOS alerts
            if sos_status:
                print("🚨 SOS ALERT TRIGGERED!")

            return JsonResponse({"status": "success"})
        except Exception as e:
            return JsonResponse({"status": "error", "message": str(e)})
    return JsonResponse({"status": "invalid method"})

from django.http import JsonResponse
from .models import SensorData

def latest_data(request):
    data = SensorData.objects.last()

    if not data:
        return JsonResponse({"status": "no data"})

    return JsonResponse({
        "heart_rate": data.heart_rate,
        "temperature": data.temperature,
        "latitude": data.latitude,
        "longitude": data.longitude,
        "sos": data.sos,
        "timestamp": data.timestamp.strftime("%Y-%m-%d %H:%M:%S")
    })
from django.core import serializers
from django.views.decorators.http import require_GET

@require_GET
def history_data(request, num=10):
    records = SensorData.objects.all().order_by('-timestamp')[:num]
    data = [
        {
            "heart_rate": r.heart_rate,
            "temperature": r.temperature,
            "latitude": r.latitude,
            "longitude": r.longitude,
            "sos": r.sos,
            "timestamp": r.timestamp.strftime("%H:%M:%S")
        }
        for r in records
    ]
    return JsonResponse(data, safe=False)
from django.contrib.auth import logout
from django.shortcuts import redirect

def logout_view(request):
    logout(request)
    return redirect('home')

from django.contrib.auth.decorators import login_required
from django.shortcuts import render

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')

@login_required(login_url='login')
def iot_dashboard(request):
    return render(request, 'iot.html')

@login_required(login_url='login')
def map_page(request):
    return render(request, 'map.html')

@login_required(login_url='login')
def ai_risk_page(request):
    return render(request, 'risk.html')

@login_required(login_url='login')
def blockchain_page(request):
    return render(request, 'blockchain.html')

from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def dashboard(request):
    return render(request, 'dashboard.html')

from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def profile(request):
    return render(request, 'profile.html')
