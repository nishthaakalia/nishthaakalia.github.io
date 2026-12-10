# Nishtha Kalia: portfolio website

**Live site: <https://nishthaakalia.github.io/>**

Portfolio of **Nishtha Kalia**, Computer Vision & Deep Learning Engineer (Medical Imaging AI): calibrated, explainable CNNs in PyTorch, leakage-aware evaluation and low-latency ONNX deployment. The site presents featured projects with live demos and real metrics, research experience, publications, agentic AI coding tools, experience, education and contact details.

[![Portfolio](https://img.shields.io/badge/Portfolio-nishthaakalia.github.io-E8B04A?style=for-the-badge&logo=googlechrome&logoColor=0F1B3D)](https://nishthaakalia.github.io/)
[![GitHub profile](https://img.shields.io/badge/GitHub-nishthaakalia-0F1B3D?style=for-the-badge&logo=github&logoColor=E8B04A)](https://github.com/nishthaakalia)

## What is on the site

| Section | Content |
|---|---|
| Hero | Title, AI-native and agentic-coding statement, key results from the brain tumour MRI project |
| About | Focus, flagship project and approach |
| Skills | Computer vision & deep learning, explainability & evaluation, programming & data, analytics & delivery |
| Featured projects | Brain tumour MRI classification (NEURO//SCAN), BEED EEG seizure-type benchmark, pan-cancer TCGA classification, Responsible AI framework (UCI Adult) |
| Research experience | IIT Ropar × NIELIT Ropar programme: capstone project (brain tumour MRI classification) and projects also built during the course (potato leaf disease YOLO11, BEED, pan-cancer) |
| Publications | Six papers and preprints, each linked to its own page |
| Agentic AI coding tools | Codex, Claude Code, Cursor, Devin and Google Antigravity with 5/5 personal ratings |
| Experience, Education, Contact | Internships, qualifications, email, LinkedIn, GitHub, ORCID |

## Design

A warm library palette: deep navy and royal blue, amber highlights, cream cards and a restrained deep-red accent. Headings use Playfair Display and body text uses Source Sans 3, both self-hosted (`assets/fonts/`).

## Technical notes

- Plain static HTML and CSS: **no JavaScript, no backend, no trackers, no cookies, no sign-up**.
- Responsive layout (checked at 390, 820 and 1440 px), keyboard focus styles, a skip link, landmark regions, descriptive alt text and `prefers-reduced-motion` support.
- SEO: title and meta description, canonical URL, Open Graph and Twitter cards (`assets/img/og-image.png`, 1200×630), JSON-LD `Person` schema, `sitemap.xml`, `robots.txt` and favicons.
- Served by GitHub Pages as a user site. The project sites (for example `/brain-tumor-mri-classification/`) are served from their own repositories and are not affected by this repository.

## Repository layout

```
index.html        the page (all content)
style.css         theme and layout
404.html          not-found page
assets/fonts/     self-hosted web fonts
assets/img/       project screenshots (WebP) and the social-sharing image
assets/tools/     logos of the agentic AI coding tools
tools/            helper scripts that build the headshot and social-sharing images
```

### Rebuilding the images

```bash
pip install pillow playwright && playwright install chromium
python tools/make_photo_assets.py SOURCE.jpg X Y W H   # crop box in source pixels (4:5)
python tools/make_og.py                                # rebuilds assets/img/og-image.png
```

Re-encoding drops EXIF and location metadata from the headshot.

## Licence

Code and layout: MIT © 2026 Nishtha Kalia. Product logos belong to their respective owners and are used only to label the tools.
