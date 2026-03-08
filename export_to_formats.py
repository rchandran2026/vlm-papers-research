#!/usr/bin/env python3
"""
Export VLM papers data to CSV and Markdown formats.
"""

import json
import csv


def load_json(filename):
    """Load JSON data from file."""
    with open(filename, 'r') as f:
        return json.load(f)


def export_all_papers_csv(papers, output_file):
    """Export all papers to CSV format."""
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)

        # Header
        writer.writerow([
            'Rank', 'Title', 'First Author', 'All Authors', 'Year',
            'Citations', 'Venue', 'URL'
        ])

        # Data rows
        for i, paper in enumerate(papers, 1):
            authors = paper.get('authors', [])
            first_author = authors[0].get('name', 'N/A') if authors else 'N/A'
            all_authors = '; '.join([a.get('name', '') for a in authors])

            writer.writerow([
                i,
                paper.get('title', 'N/A'),
                first_author,
                all_authors,
                paper.get('year', 'N/A'),
                paper.get('citationCount', 0),
                paper.get('venue', 'N/A'),
                paper.get('url', 'N/A')
            ])

    print(f"Exported all papers to {output_file}")


def export_student_papers_csv(student_papers, output_file):
    """Export papers with student authors to CSV format."""
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)

        # Header
        writer.writerow([
            'Rank', 'Title', 'First Author', 'All Authors', 'Year',
            'Citations', 'Venue', 'Student Author(s)', 'Position',
            'Paper Count', 'H-Index', 'Indicators', 'URL'
        ])

        # Data rows
        rank = 1
        for item in student_papers:
            paper = item['paper']
            student_authors = item['student_authors']

            authors = paper.get('authors', [])
            first_author = authors[0].get('name', 'N/A') if authors else 'N/A'
            all_authors = '; '.join([a.get('name', '') for a in authors])

            # Create rows for each student author
            for student in student_authors:
                writer.writerow([
                    rank,
                    paper.get('title', 'N/A'),
                    first_author,
                    all_authors,
                    paper.get('year', 'N/A'),
                    paper.get('citationCount', 0),
                    paper.get('venue', 'N/A'),
                    student.get('name', 'N/A'),
                    student.get('position', 'N/A'),
                    student.get('paper_count', 0),
                    student.get('h_index', 0),
                    student.get('reason', 'N/A'),
                    paper.get('url', 'N/A')
                ])

            rank += 1

    print(f"Exported student papers to {output_file}")


def export_markdown_table(papers, student_papers, output_file):
    """Export summary as markdown table."""
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# VLM Papers from 2025+ - Summary\n\n")
        f.write(f"**Total Papers Found:** {len(papers)}\n\n")
        f.write(f"**Papers with Potential Student Authors:** {len(student_papers)}\n\n")

        f.write("## Top 10 Papers by Citations\n\n")
        f.write("| Rank | Title | First Author | Year | Citations | Venue | Student? |\n")
        f.write("|------|-------|--------------|------|-----------|-------|----------|\n")

        # Get student paper IDs for quick lookup
        student_paper_ids = {item['paper']['paperId'] for item in student_papers}

        for i, paper in enumerate(papers[:10], 1):
            authors = paper.get('authors', [])
            first_author = authors[0].get('name', 'N/A') if authors else 'N/A'
            title = paper.get('title', 'N/A')[:80] + '...' if len(paper.get('title', '')) > 80 else paper.get('title', 'N/A')
            has_student = '✅' if paper['paperId'] in student_paper_ids else ''

            f.write(f"| {i} | {title} | {first_author} | {paper.get('year', 'N/A')} | "
                   f"{paper.get('citationCount', 0)} | {paper.get('venue', 'N/A')[:30]} | {has_student} |\n")

        f.write("\n## Papers with Potential Student Authors\n\n")
        f.write("| Rank | Title | Student Author | Position | Papers | H-Index | Citations | Year |\n")
        f.write("|------|-------|----------------|----------|--------|---------|-----------|------|\n")

        for i, item in enumerate(student_papers, 1):
            paper = item['paper']
            title = paper.get('title', 'N/A')[:60] + '...' if len(paper.get('title', '')) > 60 else paper.get('title', 'N/A')

            # List all student authors
            for student in item['student_authors']:
                f.write(f"| {i} | {title} | {student.get('name', 'N/A')} | "
                       f"{student.get('position', 'N/A')} | {student.get('paper_count', 0)} | "
                       f"{student.get('h_index', 0)} | {paper.get('citationCount', 0)} | {paper.get('year', 'N/A')} |\n")

        f.write("\n---\n\n")
        f.write("**Note:** Student detection is heuristic-based. Manual verification recommended.\n")

    print(f"Exported markdown summary to {output_file}")


def main():
    """Main function."""
    print("Loading data...")

    # Load data
    all_papers = load_json('vlm_papers_2025.json')
    student_papers = load_json('vlm_papers_with_students.json')

    print(f"Loaded {len(all_papers)} total papers")
    print(f"Loaded {len(student_papers)} papers with student authors")

    # Export to different formats
    export_all_papers_csv(all_papers, 'vlm_papers_2025.csv')
    export_student_papers_csv(student_papers, 'vlm_papers_students.csv')
    export_markdown_table(all_papers, student_papers, 'VLM_PAPERS_SUMMARY.md')

    print("\n✅ All exports completed successfully!")
    print("\nGenerated files:")
    print("  - vlm_papers_2025.csv (all papers)")
    print("  - vlm_papers_students.csv (papers with student authors)")
    print("  - VLM_PAPERS_SUMMARY.md (markdown summary table)")


if __name__ == "__main__":
    main()
