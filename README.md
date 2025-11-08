# Product Copy Generator

This project creates short product descriptions from an Excel sheet.  
It reads product details and keywords, then writes a new file with a title, short description, and bullet points.

## How it works
1. Load the Excel file that has product information.
2. Add a list of SEO keywords.
3. Run the program to make the new product copy.
4. A CSV file is saved with the results.

## Files in this project
- `pdp_agent.py` – the main Python script that does the work.
- `demo.ipynb` – a Jupyter notebook that runs the same steps.
- `pdp_output.csv` – an example output file.
- `README.md` – this file.

## To run
Open a terminal and type:
```bash
python pdp_agent.py \
  --excel ProductData.xlsx \
  --keywords "LED Desk Lamp, Adjustable Lighting, Modern Workspace" \
  --out pdp_output.csv
