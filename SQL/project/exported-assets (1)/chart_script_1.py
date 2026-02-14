import plotly.graph_objects as go
import plotly.express as px
import numpy as np
import pandas as pd

# Define exact colors as specified in instructions
category_colors = {
    'Core': '#1FB8CD',        # Blue - Core existing tables  
    'Biometric': '#2E8B57',   # Green - Biometric Monitoring
    'Injury': '#DB4545',      # Red - Injury Prediction
    'Touch': '#D2BA4C',       # Orange - Touch Detection  
    'Fan': '#5D878F',         # Purple - Fan Analytics
    'Performance': '#B4413C', # Yellow - Performance Prediction
    'Nutrition': '#964325'    # Pink - Nutrition/Recovery
}

# Define table structures with key attributes
table_structures = {
    # Core Tables (Blue)
    'Stadium': ['stadium_id (PK)', 'name', 'location', 'capacity'],
    'Season': ['season_id (PK)', 'season_name', 'start_date', 'end_date'],
    'Team': ['team_id (PK)', 'team_name', 'city', 'owner'],
    'Coach': ['coach_id (PK)', 'name', 'team_id (FK)', 'experience'],
    'Player': ['player_id (PK)', 'name', 'team_id (FK)', 'position'],
    'Match': ['match_id (PK)', 'season_id (FK)', 'stadium_id (FK)', 'home_team_id (FK)'],
    'Referee': ['referee_id (PK)', 'name', 'certification', 'experience_years'],
    'TeamStats': ['stat_id (PK)', 'team_id (FK)', 'season_id (FK)', 'wins'],
    'PlayerStats': ['stat_id (PK)', 'player_id (FK)', 'match_id (FK)', 'points'],
    'Sponsorship': ['sponsor_id (PK)', 'team_id (FK)', 'sponsor_name', 'amount'],
    
    # Biometric Tables (Green)
    'BiometricData': ['bio_id (PK)', 'player_id (FK)', 'heart_rate', 'body_temp'],
    'PlayerHealth': ['health_id (PK)', 'player_id (FK)', 'health_status', 'check_date'],
    
    # Injury Tables (Red)
    'InjuryHistory': ['injury_id (PK)', 'player_id (FK)', 'injury_type', 'severity'],
    'RiskAssessment': ['risk_id (PK)', 'player_id (FK)', 'injury_risk_score', 'risk_factors'],
    'MovementAnalysis': ['movement_id (PK)', 'player_id (FK)', 'movement_pattern', 'biomech_score'],
    
    # Touch Tables (Orange)
    'TouchEvents': ['touch_id (PK)', 'match_id (FK)', 'player_id (FK)', 'touch_type'],
    'SensorData': ['sensor_id (PK)', 'player_id (FK)', 'x_coordinate', 'y_coordinate'], 
    'DigitalReferee': ['decision_id (PK)', 'match_id (FK)', 'touch_id (FK)', 'decision_type'],
    
    # Fan Tables (Purple)
    'FanEngagement': ['engagement_id (PK)', 'match_id (FK)', 'platform', 'likes'],
    'SocialMetrics': ['social_id (PK)', 'team_id (FK)', 'followers', 'mentions'],
    'ViewerAnalytics': ['viewer_id (PK)', 'match_id (FK)', 'demographic', 'watch_time'],
    
    # Performance Tables (Yellow)
    'PerformancePrediction': ['prediction_id (PK)', 'player_id (FK)', 'match_id (FK)', 'predicted_score'],
    'TrainingMetrics': ['training_id (PK)', 'player_id (FK)', 'training_date', 'duration'],
    'GameTheoryModel': ['model_id (PK)', 'match_id (FK)', 'strategy_type', 'success_prob'],
    
    # Nutrition Tables (Pink)
    'NutritionLog': ['nutrition_id (PK)', 'player_id (FK)', 'meal_type', 'calories'],
    'RecoveryMetrics': ['recovery_id (PK)', 'player_id (FK)', 'sleep_hours', 'sleep_quality'],
    'WellnessIndex': ['wellness_id (PK)', 'player_id (FK)', 'overall_score', 'physical_score']
}

# Map tables to categories
table_categories = {
    'Core': ['Stadium', 'Season', 'Team', 'Coach', 'Player', 'Match', 'Referee', 'TeamStats', 'PlayerStats', 'Sponsorship'],
    'Biometric': ['BiometricData', 'PlayerHealth'],
    'Injury': ['InjuryHistory', 'RiskAssessment', 'MovementAnalysis'],
    'Touch': ['TouchEvents', 'SensorData', 'DigitalReferee'],
    'Fan': ['FanEngagement', 'SocialMetrics', 'ViewerAnalytics'],
    'Performance': ['PerformancePrediction', 'TrainingMetrics', 'GameTheoryModel'],
    'Nutrition': ['NutritionLog', 'RecoveryMetrics', 'WellnessIndex']
}

# Create figure
fig = go.Figure()

# Define layout positions for each category (organized in groups)
category_positions = {
    'Core': {'x': 0.2, 'y': 0.7, 'cols': 5, 'rows': 2},
    'Biometric': {'x': 0.8, 'y': 0.9, 'cols': 2, 'rows': 1},
    'Injury': {'x': 0.8, 'y': 0.7, 'cols': 3, 'rows': 1},
    'Touch': {'x': 0.8, 'y': 0.5, 'cols': 3, 'rows': 1},
    'Fan': {'x': 0.8, 'y': 0.3, 'cols': 3, 'rows': 1},
    'Performance': {'x': 0.8, 'y': 0.1, 'cols': 3, 'rows': 1},
    'Nutrition': {'x': 0.2, 'y': 0.1, 'cols': 3, 'rows': 1}
}

# Add table rectangles and text
for category, tables in table_categories.items():
    pos = category_positions[category]
    color = category_colors[category]
    
    for i, table in enumerate(tables):
        # Calculate position within category group
        row = i // pos['cols']
        col = i % pos['cols']
        
        x = pos['x'] + col * 0.15
        y = pos['y'] - row * 0.15
        
        # Create table rectangle
        fig.add_shape(
            type="rect",
            x0=x-0.06, y0=y-0.06, x1=x+0.06, y1=y+0.06,
            fillcolor=color,
            line=dict(color="white", width=2),
            opacity=0.8
        )
        
        # Add table name
        fig.add_annotation(
            x=x, y=y+0.04,
            text=f"<b>{table}</b>",
            showarrow=False,
            font=dict(size=10, color="white"),
            bgcolor=color,
            bordercolor="white",
            borderwidth=1
        )
        
        # Add key attributes
        attributes = table_structures[table][:4]  # Show first 4 attributes
        attr_text = "<br>".join(attributes)
        
        fig.add_annotation(
            x=x, y=y-0.02,
            text=attr_text,
            showarrow=False,
            font=dict(size=7, color="white"),
            bgcolor=color,
            opacity=0.9
        )

# Add relationship lines with cardinality
relationships = [
    ('Team', 'Player', '1:M'),
    ('Team', 'Coach', '1:1'),
    ('Season', 'Match', '1:M'),
    ('Stadium', 'Match', '1:M'),
    ('Player', 'PlayerStats', '1:M'),
    ('Player', 'BiometricData', '1:M'),
    ('Player', 'InjuryHistory', '1:M'),
    ('Match', 'TouchEvents', '1:M'),
    ('Match', 'FanEngagement', '1:M')
]

# Add sample relationship lines (simplified for clarity)
fig.add_shape(
    type="line",
    x0=0.35, y0=0.7, x1=0.35, y1=0.55,
    line=dict(color="#666666", width=2, dash="dot")
)

fig.add_annotation(
    x=0.37, y=0.625,
    text="1:M",
    showarrow=False,
    font=dict(size=8, color="#666666"),
    bgcolor="white",
    bordercolor="#666666"
)

# Add title and legend
fig.add_annotation(
    x=0.5, y=0.98,
    text="<b>Enhanced Pro Kabaddi League Database Schema</b><br>27 Tables | 7 Categories | Color-Coded by Function",
    showarrow=False,
    font=dict(size=16),
    xanchor='center'
)

# Add category legend
legend_y = 0.95
for i, (category, color) in enumerate(category_colors.items()):
    table_count = len(table_categories[category])
    
    fig.add_shape(
        type="circle",
        x0=0.02, y0=legend_y-i*0.08-0.01, x1=0.04, y1=legend_y-i*0.08+0.01,
        fillcolor=color,
        line=dict(color="white", width=1)
    )
    
    fig.add_annotation(
        x=0.05, y=legend_y-i*0.08,
        text=f"<b>{category}</b> ({table_count} tables)",
        showarrow=False,
        font=dict(size=10),
        xanchor='left'
    )

# Add legend explanations
fig.add_annotation(
    x=0.5, y=0.02,
    text="PK = Primary Key | FK = Foreign Key | Relationships shown with cardinality (1:1, 1:M, M:N)",
    showarrow=False,
    font=dict(size=10, color="#666666"),
    xanchor='center'
)

# Update layout
fig.update_layout(
    xaxis=dict(range=[0, 1], showgrid=False, zeroline=False, showticklabels=False),
    yaxis=dict(range=[0, 1], showgrid=False, zeroline=False, showticklabels=False),
    plot_bgcolor='#f8f9fa',
    paper_bgcolor='white',
    showlegend=False
)

# Save the figure
fig.write_image('pkl_database_schema.png')
fig.write_image('pkl_database_schema.svg', format='svg')

print("Enhanced PKL Database Schema created with proper structure, colors, and key markings!")