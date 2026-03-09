import numpy as np
from PIL import Image
from sklearn.cluster import KMeans
import os

def extract_palette(image_path, num_colors=5):
    img = Image.open(image_path).convert('RGB')
    img.thumbnail((200, 200))
    pixel_data = np.array(img).reshape(-1, 3)
    
    kmeans = KMeans(n_clusters=num_colors, n_init='auto')
    kmeans.fit(pixel_data)
    
    colors = kmeans.cluster_centers_.astype(int)
    hex_colors = [f'#{"".join(f"{c:02x}" for c in color)}' for color in colors]
    return hex_colors

def generate_html(hex_colors, output_file="palette_preview.html"):
    # This creates a simple HTML string with CSS for a beautiful layout
    html_content = """
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body { font-family: sans-serif; display: flex; justify-content: center; align-items: center; height: 100vh; margin: 0; background: #f4f4f4; }
            .container { display: flex; gap: 20px; background: white; padding: 40px; border-radius: 15px; shadow: 0 4px 6px rgba(0,0,0,0.1); }
            .color-box { width: 120px; height: 180px; border-radius: 10px; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; padding-bottom: 10px; color: white; font-weight: bold; text-shadow: 1px 1px 2px rgba(0,0,0,0.5); }
        </style>
    </head>
    <body>
        <div class="container">
    """
    
    for color in hex_colors:
        html_content += f'<div class="color-box" style="background-color: {color};"><span>{color}</span></div>'
    
    html_content += "</div></body></html>"
    
    with open(output_file, "w") as f:
        f.write(html_content)
    print(f"Success! Visual palette saved to: {output_file}")

# --- Execution ---
if (__name__ == "__main__"):
    # STEP 1: Put an image in your folder and type its name here!
    path = "scenery.avif" 
    
    if os.path.exists(path):
        palette = extract_palette(path, num_colors=5)
        print("--- Your Design Palette ---")
        for hex_code in palette:
            print(hex_code)
        
        # STEP 2: Generate the visual HTML file
        generate_html(palette)
    else:
        print(f"Error: The file '{path}' was not found. Please add it to your folder!")