from django.shortcuts import render
import plotly.express as px
from .utils import load_flight_data, clean_columns

def dashboard_view(request):
    df = load_flight_data()
    df = clean_columns(df)

    parameters = {
        "Altitude": "p-altftMSL",
        "True Airspeed": "Vtrue_ktas",
        "Pitch": "pitch_deg",
        "Roll": "roll_deg",
        "Engine RPM": "engn1_rpm",
    }
    selected_parameter = request.GET.get("parameter", "p-altftMSL")

    #Example plot
    fig = px.line(
        df,
        x='frame_time',
        y='p-altftMSL',
        title='Altitude over Time',
    )

    graph = fig.to_html(full_html=False)
    return render (request, 'dashboard/index.html', {
        'graph': graph
        })