# VLM Papers Research Tool (2025+)

A Python tool to fetch and analyze Vision-Language Model (VLM) papers from 2025 onwards, with a focus on identifying papers with potential undergraduate or Masters student authors.

## 🎯 Features

- 🔍 Fetches VLM papers from 2025+ using Semantic Scholar API
- 🎓 Identifies potential undergrad/Masters students as first or second authors
- 📊 Sorts papers by citation count
- 📁 Exports to multiple formats (JSON, CSV, Markdown)
- 🤖 Uses heuristic analysis for student detection

## 📋 Requirements

- Python 3.7+
- requests library

## 🚀 Quick Start

```bash
# Install dependencies
pip install -r requirements.txt

# Fetch papers and identify student authors
python3 fetch_vlm_papers.py

# Export to CSV and Markdown formats
python3 export_to_formats.py
```

## 📊 Output Files

After running the scripts, you'll get:

### JSON Files (Raw Data)
- `vlm_papers_2025.json` - All papers with full metadata
- `vlm_papers_with_students.json` - Papers with potential student authors

### CSV Files (Spreadsheet-Ready)
- `vlm_papers_2025.csv` - All papers in tabular format
- `vlm_papers_students.csv` - Student papers with metrics

### Markdown Files
- `VLM_PAPERS_SUMMARY.md` - Formatted summary with tables

## 🎓 Student Detection Methodology

The tool uses **heuristic analysis** to identify potential students based on:

### Indicators Used:
1. **Low publication count** (≤3 papers)
2. **Low h-index** (≤2)
3. **University affiliations** (keywords: "student", "university", etc.)

### Requirements:
- At least **2 indicators** must be present
- Only checks **first and second authors**

### ⚠️ Important Limitations

This is heuristic-based and **NOT 100% accurate**:

**May miss students who:**
- Have published many papers
- Have high citation counts
- Lack affiliation information

**May incorrectly flag non-students who:**
- Are early-career researchers
- Changed research fields recently
- Have limited publications for other reasons

✅ **Always manually verify** flagged authors!

## 📈 Results Summary

Based on the most recent run:

- **Total papers found:** 30 from 2025+
- **Papers with potential students:** 12 (40%)
- **Student authors identified:** 16 across 12 papers

### Top Paper with Student Authors:
**DHHG-TAC: Fusion of Dynamic Heterogeneous Hypergraphs and Transformer**
- Published in IEEE Transactions on Industrial Informatics
- 6 citations
- Both first and second authors flagged as potential students

## 🔧 Customization

Edit `fetch_vlm_papers.py` to customize:

```python
# Change search queries
queries = [
    "vision language model CLIP BLIP",
    "multimodal vision language pretraining",
    # Add your own queries here
]

# Change year filter
year_filter = "2025-"  # Papers from 2025 onwards

# Change number of papers per query
limit = 30
```

## 📖 API Information

Uses the **Semantic Scholar API**:
- Free, no authentication required
- Rate limited (script includes delays)
- Limited to publicly available metadata

## 📝 Files in This Repository

- `fetch_vlm_papers.py` - Main script to fetch papers and detect students
- `export_to_formats.py` - Export script for CSV/Markdown formats
- `requirements.txt` - Python dependencies
- `README.md` - This file
- `README_VLM_PAPERS.md` - Detailed documentation

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Improve student detection heuristics
- Add more export formats
- Enhance search queries
- Fix bugs

## ⚠️ Disclaimer

This tool is for research purposes only. Student detection is heuristic-based and should be used as a screening tool, not as definitive proof. Always verify results manually.

## 📄 License

MIT License - feel free to use and modify as needed.

## 🙏 Acknowledgments

- Data provided by [Semantic Scholar API](https://www.semanticscholar.org/product/api)
- Built with Python and the `requests` library

---

**Note:** For the most accurate results, always check:
- The actual paper PDFs
- Author profiles on Google Scholar
- University websites
- ORCID profiles
