import plotly.graph_objects as go
import plotly.express as px
import json

# Load the data
data = {
    "components": [
        {"name": "Input Layer", "type": "input", "items": ["Text Input", "File Upload", "Sample Data"]},
        {"name": "Extraction Engine", "type": "processing", "items": ["Email Extraction", "Phone Extraction", "Website Extraction", "Name Extraction", "Address Extraction", "Business Name Extraction"]},
        {"name": "Validation Layer", "type": "validation", "items": ["Email Validation", "Phone Validation", "Data Cleaning", "Format Standardization"]},
        {"name": "Processing Layer", "type": "processing", "items": ["Deduplication", "Filtering", "Data Structuring"]},
        {"name": "Output Layer", "type": "output", "items": ["DataFrame Display", "CSV Export", "Excel Export", "JSON Export"]}
    ]
}

# Create the flowchart
fig = go.Figure()

# Define positions and colors for each layer
layers = data["components"]
x_positions = [1, 3, 5, 7, 9]  # More spread out
colors = ['#1FB8CD', '#DB4545', '#2E8B57', '#5D878F', '#D2BA4C']

# Assign different colors to avoid confusion between processing layers
type_colors = {
    'input': '#1FB8CD',
    'processing': ['#DB4545', '#5D878F'],  # Different colors for the two processing layers
    'validation': '#2E8B57',
    'output': '#D2BA4C'
}

# Track processing layer count
processing_count = 0

# Add boxes and text for each component
for i, layer in enumerate(layers):
    # Use exact layer names but abbreviated for display
    layer_abbrev = {
        "Input Layer": "Input Layer",
        "Extraction Engine": "Extract Engine", 
        "Validation Layer": "Valid Layer",
        "Processing Layer": "Process Layer",
        "Output Layer": "Output Layer"
    }
    
    # Get color for this layer
    if layer['type'] == 'processing':
        color = type_colors['processing'][processing_count]
        processing_count += 1
    else:
        color = type_colors[layer['type']]
    
    # Calculate box height based on number of items
    num_items = len(layer['items'])
    box_height = max(3, num_items * 0.35 + 1.5)
    
    # Add main layer box with no transparency
    fig.add_shape(
        type="rect",
        x0=x_positions[i] - 0.8,
        y0=-box_height/2,
        x1=x_positions[i] + 0.8,
        y1=box_height/2,
        fillcolor=color,
        opacity=1.0,  # Full opacity
        line=dict(color='white', width=3)
    )
    
    # Add layer title with high contrast
    fig.add_trace(go.Scatter(
        x=[x_positions[i]],
        y=[box_height/2 - 0.4],
        mode='text',
        text=[layer_abbrev[layer['name']]],
        textfont=dict(size=13, color='white', family='Arial Black'),
        showlegend=False,
        hoverinfo='skip'
    ))
    
    # Add component items with better spacing
    start_y = box_height/2 - 1
    for j, item in enumerate(layer['items']):
        # Abbreviate long item names to fit 15 char limit
        item_abbrev = {
            "Text Input": "Text Input",
            "File Upload": "File Upload", 
            "Sample Data": "Sample Data",
            "Email Extraction": "Email Extract",
            "Phone Extraction": "Phone Extract",
            "Website Extraction": "Web Extract",
            "Name Extraction": "Name Extract",
            "Address Extraction": "Addr Extract",
            "Business Name Extraction": "Biz Extract",
            "Email Validation": "Email Valid",
            "Phone Validation": "Phone Valid",
            "Data Cleaning": "Data Clean",
            "Format Standardization": "Format Std",
            "Deduplication": "Dedup",
            "Filtering": "Filter",
            "Data Structuring": "Structure",
            "DataFrame Display": "DataFrame",
            "CSV Export": "CSV Export",
            "Excel Export": "Excel Export",
            "JSON Export": "JSON Export"
        }
        
        item_text = item_abbrev.get(item, item[:13])
        y_pos = start_y - (j * 0.35)
        
        fig.add_trace(go.Scatter(
            x=[x_positions[i]],
            y=[y_pos],
            mode='text',
            text=[f"• {item_text}"],
            textfont=dict(size=9, color='white', family='Arial'),
            showlegend=False,
            hoverinfo='skip'
        ))

# Add stronger arrows between layers
for i in range(len(x_positions) - 1):
    start_x = x_positions[i] + 0.8
    end_x = x_positions[i + 1] - 0.8
    
    # Main arrow line - thicker and darker
    fig.add_shape(
        type="line",
        x0=start_x,
        y0=0,
        x1=end_x,
        y1=0,
        line=dict(color='#222222', width=6),
    )
    
    # Larger arrowhead
    fig.add_shape(
        type="line",
        x0=end_x,
        y0=0,
        x1=end_x - 0.25,
        y1=0.2,
        line=dict(color='#222222', width=6),
    )
    fig.add_shape(
        type="line",
        x0=end_x,
        y0=0,
        x1=end_x - 0.25,
        y1=-0.2,
        line=dict(color='#222222', width=6),
    )

# Add legend manually with distinct layer types
legend_items = [
    {"name": "Input", "color": "#1FB8CD"},
    {"name": "Extract", "color": "#DB4545"},
    {"name": "Validation", "color": "#2E8B57"},
    {"name": "Processing", "color": "#5D878F"},
    {"name": "Output", "color": "#D2BA4C"}
]

for i, item in enumerate(legend_items):
    fig.add_trace(go.Scatter(
        x=[None],
        y=[None],
        mode='markers',
        marker=dict(size=12, color=item['color']),
        name=item['name'],
        showlegend=True
    ))

# Update layout with better spacing
fig.update_layout(
    title="Lead Extract Tool Architecture",
    xaxis=dict(
        showgrid=False,
        showticklabels=False,
        zeroline=False,
        range=[0, 10.5]
    ),
    yaxis=dict(
        showgrid=False,
        showticklabels=False,
        zeroline=False,
        range=[-3.5, 3.5]
    ),
    legend=dict(
        orientation='h',
        yanchor='bottom',
        y=-0.15,  # Move legend below chart to avoid title overlap
        xanchor='center',
        x=0.5
    ),
    plot_bgcolor='rgba(0,0,0,0)',
    paper_bgcolor='rgba(0,0,0,0)'
)

fig.update_traces(cliponaxis=False)

# Save the chart
fig.write_image("lead_extraction_flowchart.png")
fig.show()