# VLM Papers Fetcher (2025+)

Fetches top Vision-Language Model papers from 2025 onwards and identifies papers with potential undergraduate or Masters student authors.

## Features

- 🔍 Searches for VLM papers published in 2025 or later
- 🎓 Identifies potential undergrad/Masters students as first or second authors
- 📊 Sorts by citation count
- 💾 Exports results to JSON files

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python fetch_vlm_papers.py
```

The script will:
1. Search Semantic Scholar for VLM papers from 2025+
2. Check the top 30 papers for potential student authors
3. Display papers with student authors separately
4. Show all top papers by citations
5. Save results to JSON files

## Output Files

- `vlm_papers_2025.json` - All top papers from 2025+
- `vlm_papers_with_students.json` - Papers with potential student authors

## How Student Detection Works

The script uses **heuristic analysis** to identify potential students based on:

### Indicators Used:
1. **Low publication count** (≤3 papers) - Students typically have fewer publications
2. **Low h-index** (≤2) - Students generally have lower citation metrics
3. **University affiliations** - Checks for keywords like "student", "university", etc.

### Requirements:
- At least **2 indicators** must be present to flag someone as a potential student
- Only checks **first and second authors**

### Important Limitations:

⚠️ **This is heuristic-based and NOT 100% accurate:**

- May **miss** actual students if they:
  - Have published many papers
  - Have high citation counts
  - Lack affiliation information

- May **incorrectly flag** non-students who:
  - Are early-career researchers
  - Changed research fields recently
  - Have limited publications for other reasons

### Recommendations:

✅ **Always manually verify** flagged authors
✅ Check paper PDFs for author information
✅ Look up authors on Google Scholar or university websites
✅ Review author affiliations in the paper itself

## API Information

Uses the free Semantic Scholar API:
- No authentication required
- Rate limited (script includes delays)
- Limited to publicly available metadata

## Customization

Edit these variables in `main()`:
- `queries` - Modify search terms
- `year_filter` - Change year range (default: "2025-")
- `limit` - Number of papers per query (default: 30)

## Example Output

```
🎓 POTENTIAL STUDENT AUTHORS:
   - First author: Jane Doe
     Papers: 2 | h-index: 1
     Indicators: few publications (2); low h-index (1)
     Affiliations: Stanford University
```

## Notes

- Student detection is **best-effort** and should be used as a screening tool
- For accurate results, always verify with primary sources
- Semantic Scholar data may not be complete for very recent papers (2025+)
