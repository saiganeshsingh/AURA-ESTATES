from django.urls import path
from . import views

urlpatterns = [
path('', views.landing_page, name='home'),
path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
path('admin-login/', views.admin_login, name='admin_login'),
path('admin-logout/', views.admin_logout, name='admin_logout'),
path('amenities/', views.amenities, name='amenities'),
path('diagram/', views.diagram, name='diagram'),
path('insights/', views.insights_dashboard, name='insights'),
path('search/', views.search_houses, name='search'),
path('api/search/', views.search_houses_api, name='search_api'),
path('sell/', views.sell_house, name='sell'),
path('predict/', views.predict_rent, name='predict_rent'),
path('heatmap/', views.map_heatmap, name='map_heatmap'),
path('match/', views.lifestyle_match, name='lifestyle_match'),
]