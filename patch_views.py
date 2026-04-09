import re

with open(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard\dashboard\views.py', 'r', encoding='utf-8') as f:
    text = f.read()

prefix = text.split("def insights_dashboard(request):")[0]

new_func = """def insights_dashboard(request):
    # Static Data from User
    list_localities = ['Whitefield', 'Electronic City', 'Yelahanka', 'Bellandur', 'Kaggadasapura', 'Brookefield', 'Varthur', 'KR Puram']
    listings = [745, 630, 343, 313, 155, 138, 130, 118]
    
    rent_localities = ['Bellandur', 'Brookefield', 'Whitefield', 'Kaggadasapura', 'Yelahanka', 'Varthur', 'Electronic City', 'KR Puram']
    rents = [25949, 20619, 20268, 15844, 14710, 14475, 12576, 11032]

    size_localities = ['Bellandur', 'Brookefield', 'Whitefield', 'Yelahanka', 'Kaggadasapura', 'Varthur', 'Electronic City', 'KR Puram']
    sizes = [1616, 1347, 1297, 1118, 1037, 1026, 968, 883]

    gym_localities = ['Whitefield', 'Bellandur', 'Brookefield', 'Yelahanka', 'Varthur', 'Electronic City', 'Kaggadasapura', 'KR Puram']
    gyms = [53, 51, 49, 36, 35, 31, 12, 7]

    pool_localities = ['Whitefield', 'Electronic City', 'Bellandur', 'Yelahanka', 'Brookefield', 'Varthur', 'Kaggadasapura', 'KR Puram']
    pools = [350, 161, 151, 116, 61, 45, 10, 7]
    
    TRANSPARENT = 'rgba(0,0,0,0)'

    # 1. Number of Listings - Horizontal Bar Chart
    fig1 = go.Figure(go.Bar(
        x=listings[::-1],
        y=list_localities[::-1],
        orientation='h',
        marker_color='#4facfe',
        text=listings[::-1],
        textposition='auto',
    ))
    fig1.update_layout(
        title={'text': "Number of Listings", 'y':0.95, 'x':0.5, 'xanchor': 'center'},
        xaxis_title="Listings", plot_bgcolor=TRANSPARENT, paper_bgcolor=TRANSPARENT, margin={'l': 50, 'r': 50, 't': 80, 'b': 50}
    )
    chart1 = fig1.to_html()

    # 2. Average Rent - Bar Chart
    fig2 = go.Figure(go.Bar(
        x=rent_localities,
        y=rents,
        marker_color='#667eea',
        text=[f'₹{r:,.0f}' for r in rents],
        textposition='auto',
    ))
    fig2.update_layout(
        title={'text': "Average Rent Comparison", 'y':0.95, 'x':0.5, 'xanchor': 'center'},
        yaxis_title="Rent (₹)", plot_bgcolor=TRANSPARENT, paper_bgcolor=TRANSPARENT, margin={'l': 50, 'r': 50, 't': 80, 'b': 50}
    )
    chart2 = fig2.to_html()

    # 3. Average Apartment Size
    fig3 = go.Figure(go.Bar(
        x=size_localities,
        y=sizes,
        marker_color='#764ba2',
        text=[f'{s} sqft' for s in sizes],
        textposition='auto',
    ))
    fig3.update_layout(
        title={'text': "Average Apartment Size", 'y':0.95, 'x':0.5, 'xanchor': 'center'},
        yaxis_title="Size (sqft)", plot_bgcolor=TRANSPARENT, paper_bgcolor=TRANSPARENT, margin={'l': 50, 'r': 50, 't': 80, 'b': 50}
    )
    chart3 = fig3.to_html()

    # 4. Gym Availability %
    fig4 = go.Figure(go.Bar(
        x=gym_localities,
        y=gyms,
        marker_color='#f093fb',
        text=[f'{g}%' for g in gyms],
        textposition='auto',
    ))
    fig4.update_layout(
        title={'text': "Gym Availability %", 'y':0.95, 'x':0.5, 'xanchor': 'center'},
        yaxis_title="Percentage", plot_bgcolor=TRANSPARENT, paper_bgcolor=TRANSPARENT, margin={'l': 50, 'r': 50, 't': 80, 'b': 50}
    )
    chart4 = fig4.to_html()

    # 5. Swimming Pool Count
    fig5 = go.Figure(go.Bar(
        x=pool_localities,
        y=pools,
        marker_color='#f5576c',
        text=pools,
        textposition='auto',
    ))
    fig5.update_layout(
        title={'text': "Swimming Pool Count", 'y':0.95, 'x':0.5, 'xanchor': 'center'},
        yaxis_title="Count", plot_bgcolor=TRANSPARENT, paper_bgcolor=TRANSPARENT, margin={'l': 50, 'r': 50, 't': 80, 'b': 50}
    )
    chart5 = fig5.to_html()

    quick_summary = [
        {'metric': 'Most listings', 'first': 'Whitefield', 'second': 'Electronic City', 'third': 'Yelahanka'},
        {'metric': 'Highest rent', 'first': 'Bellandur', 'second': 'Brookefield', 'third': 'Whitefield'},
        {'metric': 'Largest average size', 'first': 'Bellandur', 'second': 'Brookefield', 'third': 'Whitefield'},
        {'metric': 'Newest properties', 'first': 'Varthur', 'second': 'Whitefield', 'third': 'Electronic City'},
        {'metric': 'Most gyms / pools', 'first': 'Whitefield', 'second': 'Bellandur', 'third': 'Electronic City'},
        {'metric': 'Best value (size per ₹)', 'first': 'Yelahanka', 'second': 'Electronic City', 'third': 'Varthur'},
        {'metric': 'Highest deposit', 'first': 'Bellandur', 'second': 'Brookefield', 'third': 'Whitefield'},
        {'metric': 'Most stable pricing', 'first': 'Brookefield', 'second': 'Kaggadasapura', 'third': '—'},
    ]

    personas = [
        {'persona': 'Young IT professional (budget)', 'locality': 'Electronic City', 'reason': 'Lowest rents, many compact units'},
        {'persona': 'Mid-level professional', 'locality': 'Whitefield', 'reason': 'Balanced price + huge amenity supply'},
        {'persona': 'Family looking for space', 'locality': 'Yelahanka', 'reason': 'Bigger homes, more independent feel'},
        {'persona': 'Luxury / premium segment', 'locality': 'Bellandur', 'reason': 'Highest rents, large units, prestige'},
        {'persona': 'Investor (volume + growth)', 'locality': 'Whitefield', 'reason': 'Most supply, newest properties, IT hub'},
        {'persona': 'Investor (high rental yield %)', 'locality': 'Electronic City', 'reason': 'Low entry price → better % yield potential'},
    ]

    quiz_insights = [
        {"question": "Which locality has the highest number of listings overall?", "answer": "Whitefield"},
        {"question": "Which locality has the highest rent growth potential?", "answer": "Whitefield"},
        {"question": "Which locality has the most high-amenity properties?", "answer": "Whitefield"},
        {"question": "Which locality has the highest luxury housing density?", "answer": "Bellandur"},
        {"question": "Which locality has the lowest rent volatility?", "answer": "Brookefield"},
        {"question": "Which locality has the most budget housing supply?", "answer": "Electronic City"},
        {"question": "Which locality has the highest deposit requirement properties?", "answer": "Bellandur"},
        {"question": "Which locality has the highest average floor apartments?", "answer": "Whitefield"},
        {"question": "Which locality has the highest percentage of new buildings?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of villa-type houses?", "answer": "Yelahanka"},
        {"question": "Which locality has the most affordable large houses?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest tenant demand index?", "answer": "Whitefield"},
        {"question": "Which locality has the most rental competition?", "answer": "Whitefield"},
        {"question": "Which locality has the best balance of amenities and rent?", "answer": "Brookefield"},
        {"question": "Which locality has the most IT-professional tenants?", "answer": "Electronic City"},
        {"question": "Which locality has the highest luxury rent segment share?", "answer": "Bellandur"},
        {"question": "Which locality has the highest rent per square foot?", "answer": "Bellandur"},
        {"question": "Which locality has the lowest rent per square foot?", "answer": "Electronic City"},
        {"question": "Which locality has the highest number of furnished homes?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of semi-furnished homes?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of unfurnished homes?", "answer": "Electronic City"},
        {"question": "Which locality has the highest property density clusters?", "answer": "Whitefield"},
        {"question": "Which locality has the most high-rise apartments?", "answer": "Whitefield"},
        {"question": "Which locality has the most low-rise residential buildings?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest number of apartment complexes?", "answer": "Whitefield"},
        {"question": "Which locality has the highest concentration of gated communities?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of swimming pool apartments?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of gym-enabled buildings?", "answer": "Whitefield"},
        {"question": "Which locality has the highest parking availability?", "answer": "Whitefield"},
        {"question": "Which locality has the highest lift availability?", "answer": "Whitefield"},
        {"question": "Which locality has the highest average property size?", "answer": "Yelahanka"},
        {"question": "Which locality has the smallest average property size?", "answer": "Electronic City"},
        {"question": "Which locality has the highest average deposit amount?", "answer": "Bellandur"},
        {"question": "Which locality has the lowest deposit requirements?", "answer": "Electronic City"},
        {"question": "Which locality has the highest rent premium for amenities?", "answer": "Bellandur"},
        {"question": "Which locality has the highest rental demand from bachelors?", "answer": "Electronic City"},
        {"question": "Which locality has the highest family-friendly housing supply?", "answer": "Yelahanka"},
        {"question": "Which locality has the most balanced rental segments?", "answer": "Brookefield"},
        {"question": "Which locality has the highest rent spread across listings?", "answer": "Bellandur"},
        {"question": "Which locality has the most uniform pricing structure?", "answer": "Brookefield"},
        {"question": "Which locality has the most premium apartment clusters?", "answer": "Bellandur"},
        {"question": "Which locality has the highest density of affordable apartments?", "answer": "Electronic City"},
        {"question": "Which locality has the highest tenant value index?", "answer": "Yelahanka"},
        {"question": "Which locality offers the best comfort score for tenants?", "answer": "Yelahanka"},
        {"question": "Which locality has the most luxury apartment towers?", "answer": "Bellandur"},
        {"question": "Which locality has the most rental property listings near tech hubs?", "answer": "Whitefield"},
        {"question": "Which locality has the highest rent competitiveness index?", "answer": "Whitefield"},
        {"question": "Which locality has the highest property investment interest?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of newly listed properties?", "answer": "Whitefield"},
        {"question": "Which locality has the highest availability of budget apartments?", "answer": "Electronic City"},
        {"question": "Which locality has the highest property appreciation potential?", "answer": "Whitefield"},
        {"question": "Which locality has the highest rental income potential?", "answer": "Bellandur"},
        {"question": "Which locality has the highest ROI potential for investors?", "answer": "Electronic City"},
        {"question": "Which locality has the best mix of apartment sizes?", "answer": "Brookefield"},
        {"question": "Which locality has the highest tenant comfort index?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest proportion of 3BHK homes?", "answer": "Bellandur"},
        {"question": "Which locality has the highest proportion of 1BHK homes?", "answer": "Electronic City"},
        {"question": "Which locality has the highest proportion of 2BHK homes?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of modern apartments?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of older residential houses?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest availability of luxury penthouses?", "answer": "Bellandur"},
        {"question": "Which locality has the highest mid-range housing supply?", "answer": "Brookefield"},
        {"question": "Which locality has the most rental listings suitable for students?", "answer": "Electronic City"},
        {"question": "Which locality has the highest rent premium for furnished houses?", "answer": "Bellandur"},
        {"question": "Which locality has the highest demand for semi-furnished homes?", "answer": "Whitefield"},
        {"question": "Which locality has the highest availability of unfurnished houses?", "answer": "Electronic City"},
        {"question": "Which locality has the highest number of affordable family houses?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest rent efficiency score?", "answer": "Bellandur"},
        {"question": "Which locality has the highest amenity score properties?", "answer": "Whitefield"},
        {"question": "Which locality has the highest rental property turnover?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of premium gated communities?", "answer": "Whitefield"},
        {"question": "Which locality has the highest luxury villa market?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest rent concentration in top listings?", "answer": "Bellandur"},
        {"question": "Which locality has the highest number of premium furnished apartments?", "answer": "Bellandur"},
        {"question": "Which locality has the highest density of tech-employee housing?", "answer": "Whitefield"},
        {"question": "Which locality has the highest share of studio apartments?", "answer": "Electronic City"},
        {"question": "Which locality has the highest proportion of budget rentals?", "answer": "Electronic City"},
        {"question": "Which locality has the highest high-rise apartment clusters?", "answer": "Whitefield"},
        {"question": "Which locality has the most suburban residential environment?", "answer": "Yelahanka"},
        {"question": "Which locality has the most balanced demand and supply?", "answer": "Brookefield"},
        {"question": "Which locality has the highest luxury property demand index?", "answer": "Bellandur"},
        {"question": "Which locality has the highest rental demand near business parks?", "answer": "Whitefield"},
        {"question": "Which locality has the highest tenant turnover potential?", "answer": "Electronic City"},
        {"question": "Which locality has the highest long-term tenant stability?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest real estate competition among landlords?", "answer": "Whitefield"},
        {"question": "Which locality has the highest rental market maturity?", "answer": "Whitefield"},
        {"question": "Which locality has the highest number of high-value rental contracts?", "answer": "Bellandur"},
        {"question": "Which locality has the highest demand for compact apartments?", "answer": "Electronic City"},
        {"question": "Which locality has the highest demand for spacious villas?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest amenity-to-rent value ratio?", "answer": "Brookefield"},
        {"question": "Which locality has the highest luxury rent outliers?", "answer": "Bellandur"},
        {"question": "Which locality has the most moderate pricing distribution?", "answer": "Brookefield"},
        {"question": "Which locality has the highest affordability index?", "answer": "Electronic City"},
        {"question": "Which locality has the highest tenant lifestyle index?", "answer": "Whitefield"},
        {"question": "Which locality has the highest infrastructure-driven property demand?", "answer": "Whitefield"},
        {"question": "Which locality has the highest premium housing concentration?", "answer": "Bellandur"},
        {"question": "Which locality has the highest residential comfort index?", "answer": "Yelahanka"},
        {"question": "Which locality has the highest balanced rental ecosystem?", "answer": "Brookefield"},
        {"question": "Which locality has the highest modern apartment supply?", "answer": "Whitefield"},
        {"question": "Which locality has the highest investment-friendly rental market?", "answer": "Electronic City"}
    ]

    # Group insights by locality and calculate percentages
    locality_insights = {}
    total_insights = len(quiz_insights)
    for item in quiz_insights:
        locality = item['answer']
        if locality not in locality_insights:
            locality_insights[locality] = []
        locality_insights[locality].append(item['question'])

    # Calculate percentage for each locality
    locality_data = {}
    for locality, questions in locality_insights.items():
        percentage = (len(questions) * 100) // total_insights
        locality_data[locality] = {
            'questions': questions,
            'percentage': percentage
        }

    return render(request, "dashboard/insights.html", {
        "locality_data": locality_data,
        "chart1": chart1,
        "chart2": chart2,
        "chart3": chart3,
        "chart4": chart4,
        "chart5": chart5,
        "total_insights": total_insights,
        "quick_summary": quick_summary,
        "personas": personas,
    })
"""

with open(r'c:\Users\Sai Ganesh\Desktop\realestate_dashboard\dashboard\views.py', 'w', encoding='utf-8') as f:
    f.write(prefix + new_func)

print("Updated views.py correctly.")
