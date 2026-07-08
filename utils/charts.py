print("charts.py is loading...")
import plotly.graph_objects as go


def probability_gauge(probability):

    fig = go.Figure(go.Indicator(

        mode="gauge+number",

        value=probability,

        number={"suffix":"%"},

        title={"text":"Placement Readiness"},

        gauge={

            "axis":{"range":[0,100]},

            "bar":{"color":"#2563EB"},

            "steps":[

                {"range":[0,40],"color":"#EF4444"},

                {"range":[40,70],"color":"#F59E0B"},

                {"range":[70,100],"color":"#22C55E"}

            ]

        }

    ))

    fig.update_layout(

        paper_bgcolor="#0F172A",

        font_color="white",

        height=350

    )

    return fig