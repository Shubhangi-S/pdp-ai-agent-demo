import pandas as pd
import re
import textwrap

# Configuration
BRAND_VOICE = "Innovative, reliable, and customer-centric."
TONE = "Professional, friendly, and approachable."

# Helper functions
def _clean_space(s: str) -> str:
    """Remove extra spaces and line breaks."""
    return re.sub(r"\s+", " ", str(s or "")).strip()

# Core logic
def parse_product_excel(path: str):
    """
    Reads the product information Excel file and extracts
    normalized product records as a list of dictionaries.
    """
    df = pd.read_excel(path)
    cols = {c.lower(): c for c in df.columns}

    def pick(*names):
        for n in names:
            for k, v in cols.items():
                if n in k:
                    return v
        return None

    name_col = pick("product name", "name", "title")
    feat_col = pick("feature", "key feature")
    spec_col = pick("spec", "specification")
    desc_col = pick("description", "details")
    brand_col = pick("brand")

    records = []
    for _, r in df.iterrows():
        records.append({
            "name": _clean_space(r.get(name_col, "")),
            "brand": _clean_space(r.get(brand_col, "")) or "Acme Corp",
            "features": _clean_space(r.get(feat_col, "")),
            "specs": _clean_space(r.get(spec_col, "")),
            "raw_desc": _clean_space(r.get(desc_col, "")),
        })
    return records

def enforce_limits(title: str, bullets: list):
    """Cut the title and bullet text down to the max allowed length."""
    title = (title or "")[:150]
    bullets = [(b or "")[:200] for b in bullets]
    return title, bullets

def generate_pdp_copy(rec: dict, keywords: str):
    """
    Generates the PDP title, description, and bullets for a product.
    """
    name = rec.get("name") or "Unnamed Product"
    brand = rec.get("brand") or "Acme Corp"
    features = _clean_space(rec.get("features"))
    specs = _clean_space(rec.get("specs"))
    raw = _clean_space(rec.get("raw_desc"))
    kws = _clean_space(keywords)

    # Build Title
    title = f"{name} – Adjustable, High-CRI Desk Lamp by {brand}"

    # Build Description
    desc = textwrap.fill(
        f"{brand}'s {name} delivers {BRAND_VOICE.lower()} performance for daily work. "
        f"It blends precision lighting with a {TONE.lower()} experience. "
        f"{('Details: ' + raw + '. ') if raw else ''}"
        f"{('Key features: ' + features + '. ') if features else ''}"
        f"{('Specifications: ' + specs + '. ') if specs else ''}"
        f"{('SEO focus: ' + kws + '.') if kws else ''}",
        width=100
    )

    # Build Bullets
    bullets = []
    if features:
        bullets.append(f"Key features: {features}")
    bullets.append("High color rendering (high-CRI) for truer colors and reduced eye strain.")
    bullets.append("Adjustable arm and head to position light exactly where you need it.")
    bullets.append("Energy-efficient LED design for long life and lower power use.")
    if kws:
        bullets.append(f"Optimized for: {kws}")

    # Enforce character limits
    title, bullets = enforce_limits(title, bullets)

    return {
        "title": title,
        "description": desc,
        "bullets": bullets
    }
