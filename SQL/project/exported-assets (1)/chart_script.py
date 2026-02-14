import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# Create ERD using proper notation
fig = go.Figure()

# Define entity positions and attributes
entities_data = {
    # Core/Existing Entities (Blue)
    'Stadium': {'pos': (1, 8), 'attrs': ['stadium_id (PK)', 'name', 'location', 'capacity'], 'color': '#4472C4'},
    'Season': {'pos': (1, 6), 'attrs': ['season_id (PK)', 'year', 'start_date', 'end_date'], 'color': '#4472C4'},
    'Team': {'pos': (3, 7), 'attrs': ['team_id (PK)', 'name', 'city', 'owner'], 'color': '#4472C4'},
    'Match': {'pos': (5, 7), 'attrs': ['match_id (PK)', 'season_id (FK)', 'home_team_id (FK)', 'stadium_id (FK)'], 'color': '#4472C4'},
    'Player': {'pos': (3, 5), 'attrs': ['player_id (PK)', 'team_id (FK)', 'name', 'position'], 'color': '#4472C4'},
    'Coach': {'pos': (1, 4), 'attrs': ['coach_id (PK)', 'team_id (FK)', 'name', 'experience'], 'color': '#4472C4'},
    'Referee': {'pos': (7, 8), 'attrs': ['referee_id (PK)', 'name', 'certification'], 'color': '#4472C4'},
    'TeamStats': {'pos': (5, 5), 'attrs': ['stat_id (PK)', 'team_id (FK)', 'match_id (FK)', 'points'], 'color': '#4472C4'},
    'PlayerStats': {'pos': (5, 3), 'attrs': ['stat_id (PK)', 'player_id (FK)', 'match_id (FK)', 'total_points'], 'color': '#4472C4'},
    'Sponsorship': {'pos': (1, 2), 'attrs': ['sponsor_id (PK)', 'team_id (FK)', 'sponsor_name', 'amount'], 'color': '#4472C4'},
    
    # New Feature Entities (Green)
    'BiometricData': {'pos': (7, 6), 'attrs': ['biometric_id (PK)', 'player_id (FK)', 'heart_rate', 'temperature'], 'color': '#70AD47'},
    'PlayerHealth': {'pos': (7, 4), 'attrs': ['health_id (PK)', 'player_id (FK)', 'fitness_level', 'health_status'], 'color': '#70AD47'},
    'InjuryHistory': {'pos': (9, 5), 'attrs': ['injury_id (PK)', 'player_id (FK)', 'injury_type', 'severity'], 'color': '#70AD47'},
    'RiskAssessment': {'pos': (9, 3), 'attrs': ['risk_id (PK)', 'player_id (FK)', 'injury_probability'], 'color': '#70AD47'},
    'MovementAnalysis': {'pos': (9, 7), 'attrs': ['movement_id (PK)', 'player_id (FK)', 'match_id (FK)', 'patterns'], 'color': '#70AD47'},
    'TouchEvents': {'pos': (11, 6), 'attrs': ['touch_id (PK)', 'match_id (FK)', 'raider_id (FK)', 'valid_touch'], 'color': '#70AD47'},
    'SensorData': {'pos': (11, 4), 'attrs': ['sensor_id (PK)', 'match_id (FK)', 'player_id (FK)', 'coordinates'], 'color': '#70AD47'},
    'DigitalReferee': {'pos': (11, 8), 'attrs': ['digital_ref_id (PK)', 'match_id (FK)', 'decision_type'], 'color': '#70AD47'},
    'FanEngagement': {'pos': (13, 7), 'attrs': ['engagement_id (PK)', 'match_id (FK)', 'team_id (FK)', 'platform'], 'color': '#70AD47'},
    'SocialMetrics': {'pos': (13, 5), 'attrs': ['social_id (PK)', 'team_id (FK)', 'followers', 'likes'], 'color': '#70AD47'},
    'ViewerAnalytics': {'pos': (13, 3), 'attrs': ['viewer_id (PK)', 'match_id (FK)', 'viewer_count', 'region'], 'color': '#70AD47'},
    'PerformancePrediction': {'pos': (15, 6), 'attrs': ['prediction_id (PK)', 'player_id (FK)', 'predicted_points'], 'color': '#70AD47'},
    'TrainingMetrics': {'pos': (15, 4), 'attrs': ['training_id (PK)', 'player_id (FK)', 'training_type', 'intensity'], 'color': '#70AD47'},
    'GameTheoryModel': {'pos': (15, 2), 'attrs': ['model_id (PK)', 'team_id (FK)', 'strategy_type', 'success_rate'], 'color': '#70AD47'},
    'NutritionLog': {'pos': (17, 5), 'attrs': ['nutrition_id (PK)', 'player_id (FK)', 'calories', 'protein'], 'color': '#70AD47'},
    'RecoveryMetrics': {'pos': (17, 3), 'attrs': ['recovery_id (PK)', 'player_id (FK)', 'sleep_hours', 'stress_level'], 'color': '#70AD47'},
    'WellnessIndex': {'pos': (17, 7), 'attrs': ['wellness_id (PK)', 'player_id (FK)', 'overall_score'], 'color': '#70AD47'}
}

# Key relationships with cardinalities
relationships = [
    ('Team', 'Player', '1:M'),
    ('Team', 'Coach', '1:M'),
    ('Team', 'Match', '1:M'),
    ('Match', 'Stadium', 'M:1'),
    ('Match', 'Season', 'M:1'),
    ('Match', 'PlayerStats', '1:M'),
    ('Match', 'TeamStats', '1:M'),
    ('Player', 'PlayerStats', '1:M'),
    ('Player', 'BiometricData', '1:M'),
    ('Player', 'PlayerHealth', '1:M'),
    ('Player', 'InjuryHistory', '1:M'),
    ('Player', 'RiskAssessment', '1:M'),
    ('Player', 'MovementAnalysis', '1:M'),
    ('Match', 'TouchEvents', '1:M'),
    ('Match', 'SensorData', '1:M'),
    ('Match', 'DigitalReferee', '1:M'),
    ('Match', 'FanEngagement', '1:M'),
    ('Team', 'SocialMetrics', '1:M'),
    ('Match', 'ViewerAnalytics', '1:M'),
    ('Player', 'PerformancePrediction', '1:M'),
    ('Player', 'TrainingMetrics', '1:M'),
    ('Team', 'GameTheoryModel', '1:M'),
    ('Player', 'NutritionLog', '1:M'),
    ('Player', 'RecoveryMetrics', '1:M'),
    ('Player', 'WellnessIndex', '1:M'),
    ('Team', 'Sponsorship', '1:M')
]

# Draw entity rectangles and text
for entity_name, data in entities_data.items():
    x, y = data['pos']
    color = data['color']
    attrs = data['attrs']
    
    # Draw rectangle for entity
    fig.add_shape(
        type="rect",
        x0=x-0.8, y0=y-0.6,
        x1=x+0.8, y1=y+0.6,
        line=dict(color="black", width=2),
        fillcolor=color,
        opacity=0.7
    )
    
    # Add entity name
    fig.add_annotation(
        x=x, y=y+0.3,
        text=f"<b>{entity_name}</b>",
        showarrow=False,
        font=dict(size=10, color="white"),
        bgcolor=color,
        bordercolor="black",
        borderwidth=1
    )
    
    # Add primary key and key attributes
    attr_text = "<br>".join(attrs[:3])  # Show first 3 attributes
    fig.add_annotation(
        x=x, y=y-0.1,
        text=attr_text,
        showarrow=False,
        font=dict(size=7, color="white"),
        bgcolor=color,
        opacity=0.8
    )

# Draw relationship lines
for entity1, entity2, cardinality in relationships:
    if entity1 in entities_data and entity2 in entities_data:
        x1, y1 = entities_data[entity1]['pos']
        x2, y2 = entities_data[entity2]['pos']
        
        # Draw connecting line
        fig.add_shape(
            type="line",
            x0=x1, y0=y1,
            x1=x2, y1=y2,
            line=dict(color="gray", width=1)
        )
        
        # Add cardinality label at midpoint
        mid_x, mid_y = (x1 + x2) / 2, (y1 + y2) / 2
        fig.add_annotation(
            x=mid_x, y=mid_y,
            text=cardinality,
            showarrow=False,
            font=dict(size=8, color="red"),
            bgcolor="white",
            bordercolor="red",
            borderwidth=1
        )

# Add legend boxes
fig.add_shape(
    type="rect",
    x0=0.2, y0=0.5,
    x1=2.5, y1=1.5,
    line=dict(color="black", width=2),
    fillcolor="white",
    opacity=0.9
)

fig.add_annotation(
    x=1.35, y=1.3,
    text="<b>Legend</b>",
    showarrow=False,
    font=dict(size=12, color="black")
)

# Existing entities legend
fig.add_shape(
    type="rect",
    x0=0.3, y0=1.0,
    x1=0.6, y1=1.2,
    line=dict(color="black", width=1),
    fillcolor="#4472C4",
    opacity=0.7
)

fig.add_annotation(
    x=1.2, y=1.1,
    text="Existing Entities",
    showarrow=False,
    font=dict(size=10, color="black")
)

# New feature entities legend
fig.add_shape(
    type="rect",
    x0=0.3, y0=0.7,
    x1=0.6, y1=0.9,
    line=dict(color="black", width=1),
    fillcolor="#70AD47",
    opacity=0.7
)

fig.add_annotation(
    x=1.3, y=0.8,
    text="New Feature Entities",
    showarrow=False,
    font=dict(size=10, color="black")
)

# Update layout
fig.update_layout(
    title="Pro Kabaddi League ERD",
    xaxis=dict(
        range=[0, 18],
        showgrid=False,
        zeroline=False,
        showticklabels=False
    ),
    yaxis=dict(
        range=[0, 9],
        showgrid=False,
        zeroline=False,
        showticklabels=False
    ),
    plot_bgcolor='white',
    showlegend=False,
    font=dict(family="Arial", size=10)
)

# Save the chart
fig.write_image("kabaddi_erd.png")
fig.write_image("kabaddi_erd.svg", format="svg")

print("Pro Kabaddi League ERD with proper notation created successfully!")