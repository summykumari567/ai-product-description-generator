def get_prompt(product_name, category, features, tone):

    return f"""
Write a high-quality product description.

Product Name:
{product_name}

Category:
{category}

Features:
{features}

Tone:
{tone}

Requirements:
- Around 150 words
- Professional
- SEO-friendly
- Highlight benefits
- Easy to read
"""