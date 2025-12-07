# analysis.py
# Interactive Marimo Notebook
# Email (required): 21f3000557@ds.study.iitm.ac.in

import marimo as mo

# ---------------------------------------------------------
# CELL 1: Base dataset
# This cell defines the source data used by later cells.
# Changing this dataset changes all dependent calculations.
# ---------------------------------------------------------
data = {
    "x": [1, 2, 3, 4, 5],
    "y": [5, 9, 14, 20, 27]
}

mo.md("### Base Dataset Loaded")

# ---------------------------------------------------------
# CELL 2: Interactive widget (Slider)
# This slider controls a multiplier applied to the dataset.
# ---------------------------------------------------------
factor = mo.ui.slider(1, 10, value=3, label="Multiplier")

mo.md("### Adjust the multiplier using the slider below:")
factor

# ---------------------------------------------------------
# CELL 3: Dependent computation
# This cell REACTS to changes in the slider.
# Shows how dependent cells update automatically.
# ---------------------------------------------------------
scaled_y = [val * factor.value for val in data["y"]]

mo.md(f"""
### Scaled Results  
The values have been multiplied by **{factor.value}**.

**New values:**  
{scaled_y}
""")

# ---------------------------------------------------------
# CELL 4: Dynamic markdown output
# Responds live to slider position.
# ---------------------------------------------------------
emoji = "🟢" * factor.value

mo.md(f"""
## Interactive Visualization
Slider value: **{factor.value}**

{emoji}
""")
