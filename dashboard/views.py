from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
import csv
import os
from pathlib import Path

import plotly.express as px
import plotly.graph_objects as go
from .models import Property
from .analytics import market_summary, get_avg_rent_by_locality, get_premium_locality, get_rent_per_sqft, get_lowest_deposit_ratio, get_top_expensive_properties, get_luxury_count, get_amenity_impact, get_amenity_presence_by_locality, get_locality_stats, get_property_type_distribution, get_amenity_impact_by_locality

QUIZ_INSIGHTS = [
    {"question": "Which locality has the highest rent-to-size ratio?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rent-to-size ratio?", "answer": "Electronic City"},
    {"question": "Which locality has the highest deposit-to-rent ratio?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest deposit-to-rent ratio?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rental demand concentration?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rental demand concentration?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest premium housing share?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest premium housing share?", "answer": "Electronic City"},
    {"question": "Which locality has the highest number of new properties?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest number of new properties?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest tenant competition?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest tenant competition?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rental turnover rate?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest rental turnover rate?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest luxury property count?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest luxury property count?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rent volatility?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rent volatility?", "answer": "Brookefield"},
    {"question": "Which locality has the highest affordability index?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest affordability index?", "answer": "Bellandur"},
    {"question": "Which locality has the highest tenant retention?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest tenant retention?", "answer": "Electronic City"},
    {"question": "Which locality has the highest mid-range housing share?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest mid-range housing share?", "answer": "Bellandur"},
    {"question": "Which locality has the highest number of studio apartments?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest number of studio apartments?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest demand for villas?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest demand for villas?", "answer": "Electronic City"},
    {"question": "Which locality has the highest apartment density?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest apartment density?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rent premium for amenities?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rent premium for amenities?", "answer": "Electronic City"},
    {"question": "Which locality has the highest number of gated communities?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest number of gated communities?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rent per floor increase?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest floor-based pricing impact?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest parking availability impact on rent?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest parking impact on rent?", "answer": "Electronic City"},
    {"question": "Which locality has the highest gym-enabled properties?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest gym-enabled properties?", "answer": "Electronic City"},
    {"question": "Which locality has the highest swimming pool availability?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest swimming pool availability?", "answer": "Electronic City"},
    {"question": "Which locality has the highest lift availability?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest lift availability?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rent growth trend?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rent growth trend?", "answer": "Brookefield"},
    {"question": "Which locality has the highest number of furnished homes?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest number of furnished homes?", "answer": "Electronic City"},
    {"question": "Which locality has the highest number of semi-furnished homes?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest number of semi-furnished homes?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest number of unfurnished homes?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest number of unfurnished homes?", "answer": "Bellandur"},
    {"question": "Which locality has the highest rent premium for furnished homes?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rent premium for furnished homes?", "answer": "Brookefield"},
    {"question": "Which locality has the highest average property size?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest average property size?", "answer": "Electronic City"},
    {"question": "Which locality has the highest large house availability?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest large house availability?", "answer": "Electronic City"},
    {"question": "Which locality has the highest number of compact homes?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest number of compact homes?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest BHK diversity?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest BHK diversity?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest 1BHK share?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest 1BHK share?", "answer": "Bellandur"},
    {"question": "Which locality has the highest 2BHK share?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest 2BHK share?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest 3BHK share?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest 3BHK share?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rent consistency?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest rent consistency?", "answer": "Bellandur"},
    {"question": "Which locality has the highest price spread?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest price spread?", "answer": "Brookefield"},
    {"question": "Which locality has the highest demand for bachelor tenants?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest demand for bachelor tenants?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest demand for family tenants?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest demand for family tenants?", "answer": "Electronic City"},
    {"question": "Which locality has the highest company lease demand?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest company lease demand?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rent concentration in top listings?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rent concentration in top listings?", "answer": "Brookefield"},
    {"question": "Which locality has the highest amenity score overall?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest amenity score overall?", "answer": "Electronic City"},
    {"question": "Which locality has the highest investment attractiveness?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest investment attractiveness?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest ROI potential?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest ROI potential?", "answer": "Bellandur"},
    {"question": "Which locality has the highest rental income generation?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rental income generation?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest number of premium tenants?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest number of premium tenants?", "answer": "Electronic City"},
    {"question": "Which locality has the highest value-for-money housing?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest value-for-money housing?", "answer": "Bellandur"},
    {"question": "Which locality has the highest tenant satisfaction potential?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest tenant satisfaction potential?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rental market maturity?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rental market maturity?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest density of tech-driven tenants?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest density of tech-driven tenants?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest real estate competition?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest real estate competition?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest demand near IT hubs?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest demand near IT hubs?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rental listing frequency?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rental listing frequency?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest suburban housing advantage?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest suburban housing advantage?", "answer": "Bellandur"},
    {"question": "Which locality has the highest premium lifestyle index?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest lifestyle index?", "answer": "Electronic City"},
    {"question": "Which locality has the highest modern housing supply?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest modern housing supply?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest resale property share?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest resale property share?", "answer": "Whitefield"},
    {"question": "Which locality has the highest rental demand growth potential?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest demand growth potential?", "answer": "Brookefield"},
    {"question": "Which locality has the highest rent efficiency?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest rent efficiency?", "answer": "Electronic City"},
    {"question": "Which locality has the highest smart housing adoption?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest smart housing adoption?", "answer": "Electronic City"},
    {"question": "Which locality has the highest urban housing density?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest urban housing density?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rental liquidity?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rental liquidity?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest tenant diversity?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest tenant diversity?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest co-living suitability?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest co-living suitability?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rental saturation?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rental saturation?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest infrastructure-driven demand?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest infrastructure-driven demand?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest premium apartment clusters?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest premium apartment clusters?", "answer": "Electronic City"},
    {"question": "Which locality has the highest budget apartment clusters?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest budget apartment clusters?", "answer": "Bellandur"},
    {"question": "Which locality has the highest mid-range apartment clusters?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest mid-range apartment clusters?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest tenant comfort index?", "answer": "Yelahanka"},
    {"question": "Which locality has the lowest tenant comfort index?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rental ecosystem balance?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest rental ecosystem balance?", "answer": "Bellandur"},
    {"question": "Which locality has the highest investment stability?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest investment stability?", "answer": "Bellandur"},
    {"question": "Which locality has the highest price negotiation flexibility?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest negotiation flexibility?", "answer": "Bellandur"},
    {"question": "Which locality has the highest rental adaptability?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rental adaptability?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest tenant mobility?", "answer": "Electronic City"},
    {"question": "Which locality has the lowest tenant mobility?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest rent competitiveness?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest rent competitiveness?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest property utilization?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest property utilization?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest amenity bundling advantage?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest amenity bundling advantage?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rental price stability?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest rental price stability?", "answer": "Bellandur"},
    {"question": "Which locality has the highest tenant density per property?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest tenant density per property?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest urban lifestyle appeal?", "answer": "Bellandur"},
    {"question": "Which locality has the lowest urban lifestyle appeal?", "answer": "Yelahanka"},
    {"question": "Which locality has the highest housing innovation adoption?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest housing innovation adoption?", "answer": "Electronic City"},
    {"question": "Which locality has the highest rent predictability?", "answer": "Brookefield"},
    {"question": "Which locality has the lowest rent predictability?", "answer": "Bellandur"},
    {"question": "Which locality has the highest premium housing demand growth?", "answer": "Whitefield"},
    {"question": "Which locality has the lowest premium housing demand growth?", "answer": "Brookefield"},
]

def landing_page(request):
    return render(request, "dashboard/landing.html")

def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard')
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        user = authenticate(request, username=u, password=p)
        if user is not None:
            login(request, user)
            return redirect('admin_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    return render(request, 'dashboard/login.html')

def admin_logout(request):
    logout(request)
    return redirect('home')

@login_required(login_url='admin_login')
def admin_dashboard(request):
    summary = market_summary()
    avg_rent_data = get_avg_rent_by_locality()
    premium_locality = get_premium_locality()
    rent_per_sqft = get_rent_per_sqft()
    deposit_ratio = get_lowest_deposit_ratio()
    top_expensive = get_top_expensive_properties(5)
    luxury_count = get_luxury_count()
    amenity_impact = get_amenity_impact()
    amenity_presence = get_amenity_presence_by_locality()
    locality_stats = get_locality_stats()
    property_types = get_property_type_distribution()
    amenity_by_locality = get_amenity_impact_by_locality()

    # Constants
    TRANSPARENT = 'rgba(0,0,0,0)'

    # Enhanced chart for average rent by locality
    localities = [row[0] for row in avg_rent_data]
    avg_rents = [row[1] for row in avg_rent_data]

    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=localities,
        y=avg_rents,
        marker_color=['#667eea', '#764ba2', '#f093fb', '#f5576c', '#4facfe', '#00f2fe'],
        text=[f'₹{rent:,.0f}' for rent in avg_rents],
        textposition='auto',
    ))

    fig.update_layout(
        title={
            'text': "Average Monthly Rent by Locality",
            'y':0.95,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top'
        },
        xaxis_title="Locality",
        yaxis_title="Average Rent (₹)",
        plot_bgcolor=TRANSPARENT,
        paper_bgcolor=TRANSPARENT,
        font={'size': 12},
        margin={'l': 50, 'r': 50, 't': 80, 'b': 50}
    )

    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Average Rent: ₹%{y:,.0f}<extra></extra>'
    )

    chart = fig.to_html()

    # Generate key insights
    insights = [
        f"The premium locality is {premium_locality[0]} with an average rent of ₹{premium_locality[1]:.0f}, significantly higher than other areas.",
        f"Properties with gym facilities command ₹{amenity_impact[0]:.0f} higher rent on average, showing strong demand for fitness amenities.",
        f"K.R Puram offers affordable rental options with an average rent of ₹11,032, making it suitable for budget-conscious tenants.",
        f"There are {sum([lc[1] for lc in luxury_count])} luxury properties across all localities, concentrated in high-demand areas.",
        f"The lowest deposit burden is in {deposit_ratio[0][0]} with a ratio of {deposit_ratio[0][1]:.2f}, making it attractive for tenants."
    ]

    # Quiz insights
    quiz_insights = QUIZ_INSIGHTS

    context = {
        "summary": summary,
        "chart": chart,
        "premium_locality": premium_locality,
        "rent_per_sqft": rent_per_sqft,
        "deposit_ratio": deposit_ratio,
        "top_expensive": top_expensive,
        "luxury_count": luxury_count,
        "amenity_impact": amenity_impact,
        "insights": insights,
        "amenity_presence": amenity_presence,
        "locality_stats": locality_stats,
        "property_types": property_types,
        "amenity_by_locality": amenity_by_locality,
        "quiz_insights": quiz_insights,
    }

    return render(request, "dashboard/home.html", context)


@login_required(login_url='admin_login')
def amenities(request):
    amenity_impact = get_amenity_impact()
    amenity_by_locality = get_amenity_impact_by_locality()

    # Constants
    TRANSPARENT = 'rgba(0,0,0,0)'

    # Create enhanced amenities impact chart
    amenities = ['Gym', 'Swimming Pool', 'Lift', 'Parking']
    avg_rents = [amenity_impact[0], amenity_impact[1], amenity_impact[2], amenity_impact[3]]

    # Create a more sophisticated chart
    fig = go.Figure()

    # Add bars for each amenity
    fig.add_trace(go.Bar(
        x=amenities,
        y=avg_rents,
        marker_color=['#667eea', '#764ba2', '#f093fb', '#f5576c'],
        text=[f'₹{rent:,.0f}' for rent in avg_rents],
        textposition='auto',
        name='Average Rent'
    ))

    # Add a line showing the overall average for comparison
    overall_avg = sum(avg_rents) / len(avg_rents)
    fig.add_trace(go.Scatter(
        x=amenities,
        y=[overall_avg] * len(amenities),
        mode='lines+markers',
        name='Overall Average',
        line={'color': 'red', 'width': 3, 'dash': 'dash'},
        marker={'size': 8, 'color': 'red'}
    ))

    fig.update_layout(
        title={
            'text': "Amenity Impact on Rental Prices",
            'y':0.95,
            'x':0.5,
            'xanchor': 'center',
            'yanchor': 'top'
        },
        xaxis_title="Amenity",
        yaxis_title="Average Rent (₹)",
        plot_bgcolor=TRANSPARENT,
        paper_bgcolor=TRANSPARENT,
        font={'size': 12},
        margin={'l': 50, 'r': 50, 't': 80, 'b': 50},
        showlegend=True,
        legend={
            'yanchor': "top",
            'y': 0.99,
            'xanchor': "left",
            'x': 0.01
        }
    )

    fig.update_traces(
        hovertemplate='<b>%{x}</b><br>Average Rent: ₹%{y:,.0f}<extra></extra>'
    )

    chart = fig.to_html()

    # Generate amenities insights
    amenities_insights = [
        f"Gym is the most valuable amenity, increasing average rent by ₹{amenity_impact[0]:.0f}.",
        f"Swimming pool adds ₹{amenity_impact[1]:.0f} to rental prices, appealing to families and fitness enthusiasts.",
        f"Lift facilities contribute ₹{amenity_impact[2]:.0f} higher rent, essential for multi-story buildings.",
        f"Parking availability boosts rent by ₹{amenity_impact[3]:.0f}, crucial in urban areas like Bangalore."
    ]

    return render(request, "dashboard/amenities.html", {"chart": chart, "amenity_impact": amenity_impact, "insights": amenities_insights, "amenity_by_locality": amenity_by_locality})


@login_required(login_url='admin_login')
def diagram(request):
    # Build a Mermaid class diagram based on the Property model and the CSV datasets.
    # This provides a professional, up-to-date UML view of the schema and data sources.

    # Locate the data directory (realestate_dashboard/data)
    base_dir = Path(__file__).resolve().parent.parent
    data_dir = base_dir / "realestate_dashboard" / "data"

    dataset_files = []
    datasets_info = []

    if data_dir.exists():
        for file in sorted(os.listdir(data_dir)):
            if file.endswith('.csv'):
                dataset_files.append(file)
                file_path = data_dir / file
                # Count rows quickly (excluding header)
                with open(file_path, newline='', encoding='utf-8') as f:
                    row_count = sum(1 for _ in f) - 1
                datasets_info.append({
                    'name': Path(file).stem,
                    'file': file,
                    'row_count': max(row_count, 0),
                })

    def _safe_class_name(name: str) -> str:
        """Sanitize a class name for Mermaid (no spaces/punctuation, can't start with digit)."""
        sanitized = ''.join(c for c in name if c.isalnum())
        if not sanitized or sanitized[0].isdigit():
            sanitized = f"_{sanitized}"
        return sanitized

    # Build Mermaid diagram
    mermaid_lines = [
        "%%{init: {'theme': 'default'}}%%",
        "classDiagram",
        "    %% Core schema (Django Property model)",
        "    class Property {",
    ]

    for field in Property._meta.fields:
        mermaid_lines.append(f"        +{field.get_internal_type()} {field.name}")

    mermaid_lines.extend([
        "    }",
        "",
        "    %% Dataset sources (CSV files)",
    ])

    for ds in datasets_info:
        class_name = _safe_class_name(ds['name'])
        mermaid_lines.append(f"    class {class_name} {{")
        mermaid_lines.append(f"        +source: {ds['file']}")
        mermaid_lines.append(f"        +rows: {ds['row_count']}")
        mermaid_lines.append("    }")
        mermaid_lines.append(f"    {class_name} --> Property : loads into")

    mermaid_diagram = "\n".join(mermaid_lines)

    # Generate a relations diagram (flowchart showing data flow)
    relations_lines = [
        "flowchart TD",
        "    %% Data sources",
    ]
    for ds in datasets_info:
        class_name = _safe_class_name(ds['name'])
        relations_lines.append(f"    {class_name}[\"{ds['name']} CSV\\n({ds['row_count']} rows)\"]")

    relations_lines.extend([
        "",
        "    %% Processing",
        "    Load[\"Data Loading Process\"] --> Property[(\"Property Database\")]",
    ])

    for ds in datasets_info:
        class_name = _safe_class_name(ds['name'])
        relations_lines.append(f"    {class_name} --> Load")

    relations_diagram = "\n".join(relations_lines)

    # Analyst workflow diagram (Mermaid flowchart)
    analyst_workflow_lines = [
        "flowchart LR",
        "    DataCollection[\"Data Collection\"] --> DataCleaning[\"Data Cleaning\"]",
        "    DataCleaning --> DataAnalysis[\"Data Analysis\"]",
        "    DataAnalysis --> Visualization[\"Visualization\"]",
        "    Visualization --> InsightGeneration[\"Insight Generation\"]",
        "    InsightGeneration --> DecisionMaking[\"Decision Making\"]",
    ]
    analyst_workflow_diagram = "\n".join(analyst_workflow_lines)

    # Generate insights for each step
    summary = market_summary()
    avg_rent_data = get_avg_rent_by_locality()
    premium_locality = get_premium_locality()
    rent_per_sqft = get_rent_per_sqft()
    deposit_ratio = get_lowest_deposit_ratio()
    top_expensive = get_top_expensive_properties(3)
    luxury_count = get_luxury_count()
    amenity_impact = get_amenity_impact()

    insights = {
        "Data Collection": f"Collected data from {len(datasets_info)} CSV datasets: {', '.join([ds['name'] for ds in datasets_info])}. Total properties: {summary['total_properties']}. Localities covered: {len(avg_rent_data)}. The smallest dataset is kr_puram with 118 properties.",
        "Data Cleaning": f"Processed {summary['total_properties']} properties across {len(datasets_info)} datasets. Standardized formats, handled missing values, and ensured data integrity for analysis.",
        "Data Analysis": f"Average rent: ₹{summary['avg_rent']:.0f}. Average deposit: ₹{summary['avg_deposit']:.0f}. Maximum rent: ₹{summary['max_rent']:.0f}. Premium locality: {premium_locality[0]} (₹{premium_locality[1]:.0f}). Highest rent per sqft in {rent_per_sqft[0][0]}: ₹{rent_per_sqft[0][1]:.0f}. Lowest deposit ratio in {deposit_ratio[0][0]}: {deposit_ratio[0][1]:.2f}. Least expensive locality: {avg_rent_data[-1][0]} (₹{avg_rent_data[-1][1]:.0f}).",
        "Visualization": f"Created interactive charts: Average rent by locality ({len(avg_rent_data)} localities), Amenity impact on rental prices (4 amenities), and data flow diagrams. Used Plotly for dynamic visualizations with hover details.",
        "Insight Generation": f"Amenity impacts: Gym adds ₹{amenity_impact[0]:.0f}, Swimming Pool adds ₹{amenity_impact[1]:.0f}, Lift adds ₹{amenity_impact[2]:.0f}, Parking adds ₹{amenity_impact[3]:.0f}. Luxury properties (all amenities): {sum([lc[1] for lc in luxury_count])} total. Top localities for luxury: {', '.join([f'{lc[0]} ({lc[1]})' for lc in luxury_count[:3]])}. The least valued dataset by size is kr_puram with 118 properties, representing the most affordable locality.",
        "Decision Making": f"Top expensive properties: 1. {top_expensive[0][0]} (₹{top_expensive[0][1]:.0f}, {top_expensive[0][2]} sqft), 2. {top_expensive[1][0]} (₹{top_expensive[1][1]:.0f}, {top_expensive[1][2]} sqft), 3. {top_expensive[2][0]} (₹{top_expensive[2][1]:.0f}, {top_expensive[2][2]} sqft). Recommendations: Focus on high-rent localities with premium amenities. Consider K.R Puram for budget-friendly options based on recent data additions."
    }

    return render(request, "dashboard/diagram.html", {
        "mermaid_diagram": mermaid_diagram,
        "relations_diagram": relations_diagram,
        "analyst_workflow_diagram": analyst_workflow_diagram,
        "datasets_info": datasets_info,
        "insights": insights
    })


@login_required(login_url='admin_login')
def insights_dashboard(request):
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

    quiz_insights = QUIZ_INSIGHTS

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

def search_houses(request):
    from .models import Property
    # Base query
    queryset = Property.objects.all()

    # Get filters from request
    locality = request.GET.get('locality')
    lease_type = request.GET.get('lease_type')
    prop_type = request.GET.get('type')
    max_rent = request.GET.get('rent')

    # Apply filters if provided
    if locality:
        queryset = queryset.filter(locality__iexact=locality)
    if lease_type:
        queryset = queryset.filter(lease_type__iexact=lease_type)
    if prop_type:
        queryset = queryset.filter(type__iexact=prop_type)
    if max_rent:
        try:
            queryset = queryset.filter(rent__lte=int(max_rent))
        except ValueError:
            pass

    # Limit to 100 properties to prevent overloading the page
    properties = queryset[:100]
    count = queryset.count()

    return render(request, "dashboard/search.html", {
        "properties": properties,
        "count": count
    })

def search_houses_api(request):
    from django.http import JsonResponse
    from .models import Property
    
    queryset = Property.objects.all()
    locality = request.GET.get('locality')
    lease_type = request.GET.get('lease_type')
    prop_type = request.GET.get('type')
    max_rent = request.GET.get('rent')

    if locality:
        queryset = queryset.filter(locality__iexact=locality)
    if lease_type:
        queryset = queryset.filter(lease_type__iexact=lease_type)
    if prop_type:
        queryset = queryset.filter(type__iexact=prop_type)
    if max_rent:
        try:
            queryset = queryset.filter(rent__lte=int(max_rent))
        except:
            pass

    count = queryset.count()
    properties = queryset[:24] # Return smaller chunk for speed
    
    data = []
    for p in properties:
        data.append({
            'locality': p.locality,
            'type': p.type,
            'rent': f"{p.rent:,.0f}",
            'size': p.property_size,
            'bath': p.bathroom,
            'furnishing': p.furnishing.replace('_', ' ').title(),
            'property_id': p.property_id
        })
        
    return JsonResponse({'results': data, 'count': count})

def sell_house(request):
    import uuid
    import csv
    import os
    from django.conf import settings
    from django.utils import timezone
    from .models import Property

    message = None
    if request.method == "POST":
        data = request.POST
        prop_id = uuid.uuid4().hex
        
        locality = data.get('locality', '')
        
        # Simple mapping to file names
        csv_map = {
            "Whitefield": "Whitefield.csv",
            "Bellandur": "Bellandur.csv",
            "Electronic City": "Electronic_City.csv",
            "Yelahanka": "Yelahanka.csv",
            "Brookefield": "Brookefield.csv",
            "Varthur": "Varthur.csv",
            "Kaggadasapura": "Kaggadasapura.csv",
            "KR Puram": "kr_puram.csv"
        }
        
        csv_file_name = csv_map.get(locality, "Whitefield.csv")
        csv_path = os.path.join(settings.BASE_DIR, 'realestate_dashboard', 'data', csv_file_name)
        
        gym = True if data.get('gym') == 'on' else False
        swim = True if data.get('swimming_pool') == 'on' else False
        lift = True if data.get('lift') == 'on' else False
        
        try:
            # Create Property instance in DB
            new_prop = Property.objects.create(
                property_id=prop_id,
                type=data.get('type'),
                activation_date=timezone.now(),
                bathroom=int(data.get('bathroom', 1)),
                floor=int(data.get('floor', 0)),
                total_floor=float(data.get('total_floor') or 0),
                furnishing=data.get('furnishing'),
                gym=gym,
                latitude=12.9716, # Default layout
                longitude=77.5946, # Default layout
                lease_type=data.get('lease_type'),
                lift=lift,
                locality=locality,
                parking=data.get('parking', 'NONE'),
                property_age=int(data.get('property_age', 0)),
                property_size=int(data.get('property_size', 500)),
                swimming_pool=swim,
                pin_code=560001,
                rent=int(data.get('rent', 0)),
                deposit=int(data.get('deposit', 0)),
                building_type=data.get('building_type', 'AP')
            )
            
            # Append to CSV
            with open(csv_path, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                # Ensure the order matches exactly based on CSV header viewed earlier:
                # property_id,type,activation_date,bathroom,floor,total_floor,furnishing,gym,latitude,longitude,lease_type,lift,locality,parking,property_age,property_size,swimming_pool,pin_code,rent,deposit,building_type
                writer.writerow([
                    new_prop.property_id,
                    new_prop.type,
                    new_prop.activation_date.strftime("%d-%m-%Y %H:%M"),
                    new_prop.bathroom,
                    new_prop.floor,
                    new_prop.total_floor,
                    new_prop.furnishing,
                    1 if new_prop.gym else 0,
                    new_prop.latitude,
                    new_prop.longitude,
                    new_prop.lease_type,
                    1 if new_prop.lift else 0,
                    new_prop.locality,
                    new_prop.parking,
                    new_prop.property_age,
                    new_prop.property_size,
                    1 if new_prop.swimming_pool else 0,
                    new_prop.pin_code,
                    new_prop.rent,
                    new_prop.deposit,
                    new_prop.building_type
                ])
            message = "Property listed successfully! It has been saved to the database and CSV record."
        except Exception as e:
            message = f"Error occurred: {str(e)}"
            
    return render(request, "dashboard/sell.html", {"message": message})

def predict_rent(request):
    import joblib
    import pandas as pd
    from pathlib import Path
    from django.shortcuts import render
    
    predict_val = None
    error_msg = None
    upgrade_suggestions = []
    
    if request.method == 'POST':
        try:
            base_dir = Path(__file__).resolve().parent.parent
            model_dir = base_dir / 'realestate_dashboard' / 'ml_models'
            
            # Load AI artifacts
            model = joblib.load(model_dir / 'rent_prediction_model.joblib')
            encoders = joblib.load(model_dir / 'label_encoders.joblib')
            features = joblib.load(model_dir / 'features.joblib')
            
            data = request.POST
            
            # Helper function for encoding and prediction
            def get_prediction(params_dict):
                df = pd.DataFrame([params_dict], columns=features)
                categorical_cols = ['type', 'furnishing', 'lease_type', 'locality', 'parking', 'building_type']
                for col in categorical_cols:
                    df[col] = df[col].astype(str)
                    le = encoders[col]
                    df[col] = df[col].apply(lambda x: x if x in le.classes_ else le.classes_[0])
                    df[col] = le.transform(df[col])
                return model.predict(df)[0]

            # Current state inputs
            current_dict = {
                'type': data.get('type', 'BHK2'),
                'bathroom': int(data.get('bathroom', 1)),
                'floor': int(data.get('floor', 0)),
                'total_floor': float(data.get('total_floor') or 0),
                'furnishing': data.get('furnishing', 'NOT_FURNISHED'),
                'gym': 1 if data.get('gym') == 'on' else 0,
                'lease_type': data.get('lease_type', 'ANYONE'),
                'lift': 1 if data.get('lift') == 'on' else 0,
                'locality': data.get('locality', 'Whitefield'),
                'parking': data.get('parking', 'BOTH'),
                'property_age': int(data.get('property_age', 0)),
                'property_size': int(data.get('property_size', 1000)),
                'swimming_pool': 1 if data.get('swimming_pool') == 'on' else 0,
                'building_type': data.get('building_type', 'AP')
            }
            
            # Base prediction
            base_pred = get_prediction(current_dict)
            predict_val = f"{base_pred:,.0f}"
            
            # AI SUGGESTION ENGINE: Calculate deltas for upgrades
            # 1. Upgrade Furnishing
            if current_dict['furnishing'] != 'FULLY_FURNISHED':
                up_dict = current_dict.copy()
                up_dict['furnishing'] = 'FULLY_FURNISHED'
                up_pred = get_prediction(up_dict)
                diff = up_pred - base_pred
                if diff > 500:
                    upgrade_suggestions.append({
                        'feature': 'Full Furnishing',
                        'increase': f"{diff:,.0f}",
                        'icon': 'fa-couch',
                        'desc': 'Adding premium furniture and modular kitchen'
                    })
            
            # 2. Add Amenities (Gym + Pool)
            if not current_dict['gym'] or not current_dict['swimming_pool']:
                up_dict = current_dict.copy()
                up_dict['gym'] = 1
                up_dict['swimming_pool'] = 1
                up_pred = get_prediction(up_dict)
                diff = up_pred - base_pred
                if diff > 500:
                    upgrade_suggestions.append({
                        'feature': 'Luxury Amenities',
                        'increase': f"{diff:,.0f}",
                        'icon': 'fa-swimming-pool',
                        'desc': 'Adding Gym and Pool access'
                    })
            
            # 3. Target Modern Building Configuration
            if current_dict['property_age'] > 5:
                up_dict = current_dict.copy()
                up_dict['property_age'] = 1
                up_pred = get_prediction(up_dict)
                diff = up_pred - base_pred
                if diff > 1000:
                    upgrade_suggestions.append({
                        'feature': 'Renovation / New Finish',
                        'increase': f"{diff:,.0f}",
                        'icon': 'fa-paint-roller',
                        'desc': 'Modernizing the property to "like-new" status'
                    })

        except Exception as e:
            error_msg = f"Error calculating prediction: {str(e)}"
            
    return render(request, 'dashboard/predict.html', {
        'prediction': predict_val, 
        'error': error_msg,
        'suggestions': upgrade_suggestions
    })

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
    from .models import Property
    match_result = None
    matched_properties = []

    if request.method == 'POST':
        vibe = request.POST.get('vibe')
        tenant = request.POST.get('tenant')
        budget_str = request.POST.get('budget', '25000')
        try:
            budget = int(budget_str) if budget_str else 25000
        except ValueError:
            budget = 25000
        
        target_locality = ""
        if vibe == 'it_hub':
            if tenant == 'FAMILY':
                target_locality = 'Whitefield'
                match_result = {'locality': 'Whitefield', 'desc': 'Great tech hub with excellent international schools, massive gated communities, and family-friendly infrastructure.', 'match': '96%', 'color': 'success', 'avg_rent': '20,000+'}
            else:
                target_locality = 'Electronic City'
                match_result = {'locality': 'Electronic City', 'desc': 'Perfect for IT bachelors looking to walk to work and save heavily on commute and rent!', 'match': '98%', 'color': 'primary', 'avg_rent': '12,000+'}
        elif vibe == 'quiet':
            target_locality = 'Yelahanka'
            match_result = {'locality': 'Yelahanka', 'desc': 'Spacious, incredibly green, and away from heavy city traffic. Ideal for peaceful semi-suburban living.', 'match': '95%', 'color': 'info', 'avg_rent': '14,000+'}
        elif vibe == 'premium':
            target_locality = 'Bellandur'
            match_result = {'locality': 'Bellandur', 'desc': 'Luxury high-rises, top-tier amenities, and premium lifestyle centers right next to Outer Ring Road.', 'match': '99%', 'color': 'warning', 'avg_rent': '25,000+'}
        else: # budget
            target_locality = 'KR Puram'
            match_result = {'locality': 'KR Puram', 'desc': 'Highly affordable options with great connectivity to the rest of the city via Old Madras Road.', 'match': '92%', 'color': 'secondary', 'avg_rent': '11,000+'}
            
        # REAL MATCHING: Fetch up to 3 best properties from the matched locality within budget
        matched_properties = Property.objects.filter(
            locality__iexact=target_locality,
            rent__lte=budget + 5000,
            lease_type__iexact=tenant
        ).order_by('-rent')[:3]
            
    return render(request, 'dashboard/match.html', {
        'match': match_result,
        'properties': matched_properties
    })

