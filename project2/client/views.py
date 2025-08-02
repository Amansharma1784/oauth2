
from django.shortcuts import redirect,render
from django.http import HttpResponse,HttpResponseBadRequest,HttpResponseServerError
import requests

OAUTH_SERVER = 'http://127.0.0.1:8000'
CLIENT_ID = 'EY2frwmYDQAjQNmREeYoZIRs9XXYAO6j4hzUv9Ru'
CLIENT_SECRET = 'wpAx0qPM6ldDoBuWyU8uqxO3H8trgZwmaIGpuc4eIRJsp18wqtrjb8ioM7r5ZmicDMPARVbtEFg01vi3DVM1MjIzfvTgM9tPcFebiE4qnc5tBq1h2kTeyU2XsoguWKbm'
REDIRECT_URI = 'http://127.0.0.1:8001/callback/'  # must exactly match the registered URI

def index(request):
    return render(request,'index.html')

def login(request):
    authorize_url = f"{OAUTH_SERVER}/o/authorize/?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}"
    return redirect(authorize_url)


def callback(request):
    code = request.GET.get('code')

    if not code:
        return HttpResponseBadRequest("Missing 'code' parameter")
    try:
        # Token exchange example (adjust URL/client details as needed)
        response = requests.post('http://127.0.0.1:8000/o/token/', data={
            'grant_type': 'authorization_code',
            'code': code,
            'redirect_uri': REDIRECT_URI,
            'client_id': CLIENT_ID,
            'client_secret':CLIENT_SECRET ,
        })

        if response.status_code != 200:
            return HttpResponse(f"Failed to retrieve token: {response.text}", status=500)

        token_data = response.json()
        access_token=token_data.get('access_token')
        if not access_token:
            return HttpResponseServerError("no access token in response")
        headers = {'Authorization': f'Bearer {access_token}'}
        req=requests.get('http://127.0.0.1:8000/userdata/' ,headers=headers)

        if req.status_code == 200:
            data=req.json()
            return render(request,'show_data.html',{'users':data})#HttpResponse(f"access_data: {req.text}")
        else: 
            return HttpResponse(f"failed to access data:{req.status_code}-{req.text}")

    except Exception as e:
        return HttpResponse(f"An error occurred: {str(e)}", status=500)
    

    

    

    


    
