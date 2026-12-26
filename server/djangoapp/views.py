from django.http import JsonResponse
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.models import User
import logging
import json
from django.views.decorators.csrf import csrf_exempt
from .models import CarMake, CarModel
from .populate import initiate
from .restapis import (
    analyze_review_sentiments,
    get_request,
    post_review,
)


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)


# Create a `logout_request` view to handle sign out request
def logout_request(request):
    logout(request)
    data = {"userName": ""}
    return JsonResponse(data)


# Create a `registration` view to handle sign up request
@csrf_exempt
def registration(request):
    data = json.loads(request.body)
    username = data['userName']
    if User.objects.filter(username=username).exists():
        return JsonResponse(
            {"userName": username, "error": "Already Registered"}
        )
    user = User.objects.create_user(
        username=username,
        password=data['password'],
        first_name=data['firstName'],
        last_name=data['lastName'],
        email=data['email'],
    )
    login(request, user)
    return JsonResponse({"userName": username, "status": "Authenticated"})


# Create a `get_cars` view to list all car makes and models
def get_cars(request):
    if not CarMake.objects.exists():
        initiate()
    car_models = CarModel.objects.select_related('car_make')
    cars = [
        {"CarModel": car.name, "CarMake": car.car_make.name}
        for car in car_models
    ]
    return JsonResponse({"CarModels": cars})


# List all dealerships, or only the ones in a given state
def get_dealerships(request, state="All"):
    endpoint = "/fetchDealers"
    if state != "All":
        endpoint = f"/fetchDealers/{state}"
    dealers = get_request(endpoint)
    if dealers is None:
        return JsonResponse({"status": 502, "message": "Backend unavailable"})
    return JsonResponse({"status": 200, "dealers": dealers})


# List the reviews of a dealer, each with its sentiment
def get_dealer_reviews(request, dealer_id):
    reviews = get_request(f"/fetchReviews/dealer/{dealer_id}")
    if reviews is None:
        return JsonResponse({"status": 502, "message": "Backend unavailable"})
    for review in reviews:
        result = analyze_review_sentiments(review['review'])
        review['sentiment'] = result['sentiment'] if result else "neutral"
    return JsonResponse({"status": 200, "reviews": reviews})


# Show the details of a dealer
def get_dealer_details(request, dealer_id):
    dealer = get_request(f"/fetchDealer/{dealer_id}")
    if dealer is None:
        return JsonResponse({"status": 502, "message": "Backend unavailable"})
    return JsonResponse({"status": 200, "dealer": dealer})


# Submit a review, for logged-in users only
@csrf_exempt
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse({"status": 403, "message": "Unauthorized"})
    try:
        post_review(json.loads(request.body))
        return JsonResponse({"status": 200})
    except Exception as err:
        logger.error("Error posting review: %s", err)
        return JsonResponse(
            {"status": 500, "message": "Error in posting review"}
        )
