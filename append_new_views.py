import os
import sys

new_views = """
def map_heatmap(request):
    import pandas as pd
    import plotly.express as px
    import plotly.graph_objects as go
    from django.shortcuts import render
    from .models import Property
    
    props = Property.objects.all().values('latitude', 'longitude', 'rent', 'locality', 'property_size', 'type')
    df = pd.DataFrame(list(props))
    
    if len(df) > 0:
        fig = px.scatter_mapbox(
            df, 
            lat='latitude', 
            lon='longitude', 
            color='rent', 
            size='property_size',
            color_continuous_scale=px.colors.cyclical.IceFire, 
            size_max=20, 
            zoom=10,
            mapbox_style='carto-positron', 
            hover_name='locality',
            hover_data={'rent': True, 'property_size': True, 'type': True, 'latitude': False, 'longitude': False},
            title='Bangalore Rental Yield Hotspots'
        )
        fig.update_layout(
            margin={'r':0, 't':50, 'l':0, 'b':0}, 
            paper_bgcolor='rgba(0,0,0,0)', 
            plot_bgcolor='rgba(0,0,0,0)',
            font={'family': 'Outfit'}
        )
        chart = fig.to_html(config={'displayModeBar': False})
    else:
        chart = '<div class="text-center p-5 text-muted"><i class="fas fa-map-marked-alt fa-3x mb-3"></i><h4>No coordinates available in the database for mapping.</h4></div>'
        
    return render(request, 'dashboard/heatmap.html', {'chart': chart})

def lifestyle_match(request):
    from django.shortcuts import render
    match_result = None
    if request.method == 'POST':
        vibe = request.POST.get('vibe')
        tenant = request.POST.get('tenant')
        budget = int(request.POST.get('budget', 20000))
        
        if vibe == 'it_hub':
            if tenant == 'FAMILY':
                match_result = {'locality': 'Whitefield', 'desc': 'Great tech hub with excellent international schools, massive gated communities, and family-friendly infrastructure.', 'match': '96%', 'color': 'success', 'avg_rent': '20,000+'}
            else:
                match_result = {'locality': 'Electronic City', 'desc': 'Perfect for IT bachelors looking to walk to work and save heavily on commute and rent!', 'match': '98%', 'color': 'primary', 'avg_rent': '12,000+'}
        elif vibe == 'quiet':
            match_result = {'locality': 'Yelahanka', 'desc': 'Spacious, incredibly green, and away from heavy city traffic. Ideal for peaceful semi-suburban living.', 'match': '95%', 'color': 'info', 'avg_rent': '14,000+'}
        elif vibe == 'premium':
            match_result = {'locality': 'Bellandur', 'desc': 'Luxury high-rises, top-tier amenities, and premium lifestyle centers right next to Outer Ring Road.', 'match': '99%', 'color': 'warning', 'avg_rent': '25,000+'}
        else: # budget
            match_result = {'locality': 'KR Puram', 'desc': 'Highly affordable options with great connectivity to the rest of the city via Old Madras Road.', 'match': '92%', 'color': 'secondary', 'avg_rent': '11,000+'}
            
    return render(request, 'dashboard/match.html', {'match': match_result})
"""

with open(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard\dashboard\views.py', 'a', encoding='utf-8') as f:
    f.write(new_views)
