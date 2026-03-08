#!/usr/bin/env python3
"""
Fetch top Vision-Language Model (VLM) papers by citations from 2025 onwards.
Identifies papers with undergrad/Masters students as first or second authors.
Uses the Semantic Scholar API to search and retrieve papers.
"""

import requests
import json
from typing import List, Dict, Optional, Tuple
import time
import re


def search_semantic_scholar(query: str, limit: int = 50, year_filter: str = "2025-") -> List[Dict]:
    """
    Search Semantic Scholar for papers matching the query.

    Args:
        query: Search query string
        limit: Maximum number of results to return
        year_filter: Year filter in format "YYYY-" for from year onwards

    Returns:
        List of paper dictionaries
    """
    base_url = "https://api.semanticscholar.org/graph/v1/paper/search"

    params = {
        'query': query,
        'limit': limit,
        'year': year_filter,
        'fields': 'paperId,title,authors,year,citationCount,abstract,url,venue,publicationDate'
    }

    try:
        response = requests.get(base_url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        return data.get('data', [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching from Semantic Scholar: {e}")
        return []


def get_paper_details(paper_id: str) -> Dict:
    """Get detailed information about a specific paper."""
    base_url = f"https://api.semanticscholar.org/graph/v1/paper/{paper_id}"

    params = {
        'fields': 'paperId,title,authors,year,citationCount,abstract,url,venue,publicationDate,influentialCitationCount'
    }

    try:
        response = requests.get(base_url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching paper details: {e}")
        return {}


def get_author_details(author_id: str) -> Dict:
    """Get detailed information about an author from Semantic Scholar."""
    base_url = f"https://api.semanticscholar.org/graph/v1/author/{author_id}"

    params = {
        'fields': 'authorId,name,paperCount,citationCount,hIndex,affiliations'
    }

    try:
        response = requests.get(base_url, params=params, timeout=30)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        return {}


def is_likely_student(author_info: Dict, author_name: str, paper_year: int) -> Tuple[bool, str]:
    """
    Heuristic check if an author is likely an undergrad/Masters student.

    Returns:
        Tuple of (is_likely_student, reason)
    """
    reasons = []

    # Heuristic 1: Low paper count (students typically have fewer publications)
    paper_count = author_info.get('paperCount', 0)
    if paper_count > 0 and paper_count <= 3:
        reasons.append(f"few publications ({paper_count})")

    # Heuristic 2: Low h-index (students typically have lower h-index)
    h_index = author_info.get('hIndex', 0)
    if h_index <= 2:
        reasons.append(f"low h-index ({h_index})")

    # Heuristic 3: Check affiliations for university keywords
    affiliations = author_info.get('affiliations', [])
    student_keywords = ['student', 'undergraduate', 'masters', 'bachelor', 'university']

    for affiliation in affiliations:
        affiliation_lower = affiliation.lower() if isinstance(affiliation, str) else ''
        if any(keyword in affiliation_lower for keyword in student_keywords):
            reasons.append(f"affiliation: {affiliation}")

    # Heuristic 4: Recent first publication (likely student if started recently)
    # This requires checking publication years, but we'll skip for now

    is_student = len(reasons) >= 2  # Need at least 2 indicators
    reason_str = "; ".join(reasons) if reasons else "No student indicators"

    return is_student, reason_str


def check_student_authors(paper: Dict) -> Optional[Dict]:
    """
    Check if first or second author is likely a student.

    Returns:
        Dict with student info if found, None otherwise
    """
    authors = paper.get('authors', [])
    if len(authors) < 1:
        return None

    paper_year = paper.get('year', 2025)
    student_info = []

    # Check first two authors
    for idx, author in enumerate(authors[:2]):
        author_id = author.get('authorId')
        author_name = author.get('name', 'Unknown')

        if not author_id:
            continue

        # Get author details
        author_details = get_author_details(author_id)
        time.sleep(0.5)  # Rate limiting

        if author_details:
            is_student, reason = is_likely_student(author_details, author_name, paper_year)

            if is_student:
                student_info.append({
                    'position': 'First author' if idx == 0 else 'Second author',
                    'name': author_name,
                    'author_id': author_id,
                    'reason': reason,
                    'paper_count': author_details.get('paperCount', 0),
                    'h_index': author_details.get('hIndex', 0),
                    'affiliations': author_details.get('affiliations', [])
                })

    return student_info if student_info else None


def format_paper(paper: Dict, rank: int, student_info: Optional[List[Dict]] = None) -> str:
    """Format paper information for display."""
    title = paper.get('title', 'N/A')
    year = paper.get('year', 'N/A')
    citations = paper.get('citationCount', 0)
    authors = paper.get('authors', [])
    author_names = ', '.join([a.get('name', '') for a in authors[:3]])
    if len(authors) > 3:
        author_names += ' et al.'

    url = paper.get('url', 'N/A')
    venue = paper.get('venue', 'N/A')

    abstract = paper.get('abstract', '')
    if abstract:
        abstract_preview = abstract[:200] + '...' if len(abstract) > 200 else abstract
    else:
        abstract_preview = 'No abstract available'

    output = f"\n{rank}. {title}\n"
    output += f"   Authors: {author_names}\n"
    output += f"   Year: {year} | Venue: {venue}\n"
    output += f"   Citations: {citations:,}\n"
    output += f"   URL: {url}\n"

    # Add student author information if available
    if student_info:
        output += f"   🎓 POTENTIAL STUDENT AUTHORS:\n"
        for student in student_info:
            output += f"      - {student['position']}: {student['name']}\n"
            output += f"        Papers: {student['paper_count']} | h-index: {student['h_index']}\n"
            output += f"        Indicators: {student['reason']}\n"
            if student.get('affiliations'):
                output += f"        Affiliations: {', '.join(student['affiliations'][:2])}\n"

    output += f"   Abstract: {abstract_preview}\n"

    return output


def main():
    """Main function to fetch and display top VLM papers from 2025+."""
    print("=" * 80)
    print("TOP VISION-LANGUAGE MODEL (VLM) PAPERS BY CITATIONS (2025+)")
    print("Identifying papers with potential undergrad/Masters student authors")
    print("=" * 80)

    # Search queries for different aspects of VLMs
    queries = [
        "vision language model CLIP BLIP",
        "multimodal vision language pretraining",
        "visual question answering transformer",
        "image text matching",
        "vision transformer multimodal",
    ]

    all_papers = {}

    print("\nFetching papers from Semantic Scholar (2025 onwards)...")

    for query in queries:
        print(f"Searching: {query}")
        papers = search_semantic_scholar(query, limit=30, year_filter="2025-")

        # Add papers to dictionary (deduplicate by paperId)
        for paper in papers:
            paper_id = paper.get('paperId')
            if paper_id and paper_id not in all_papers:
                all_papers[paper_id] = paper

        time.sleep(1)  # Be respectful to the API

    # Sort papers by citation count
    sorted_papers = sorted(
        all_papers.values(),
        key=lambda x: x.get('citationCount', 0),
        reverse=True
    )

    print(f"\n\nFound {len(sorted_papers)} unique papers from 2025+")
    print(f"\nChecking for potential student authors (this may take a while)...\n")

    # Check for student authors
    papers_with_students = []
    all_papers_data = []

    for i, paper in enumerate(sorted_papers[:30], 1):  # Check top 30
        print(f"Checking paper {i}/30: {paper.get('title', '')[:60]}...")

        student_info = check_student_authors(paper)

        paper_data = {
            'paper': paper,
            'student_info': student_info
        }
        all_papers_data.append(paper_data)

        if student_info:
            papers_with_students.append(paper_data)

    # Display papers with potential students
    print("\n" + "=" * 80)
    print(f"PAPERS WITH POTENTIAL UNDERGRAD/MASTERS STUDENT AUTHORS ({len(papers_with_students)} found)")
    print("=" * 80)

    if papers_with_students:
        for i, paper_data in enumerate(papers_with_students, 1):
            print(format_paper(paper_data['paper'], i, paper_data['student_info']))
    else:
        print("\nNo papers with clear student author indicators found.")
        print("Note: Student detection is heuristic-based and may miss some students.")

    # Display all top papers
    print("\n" + "=" * 80)
    print(f"ALL TOP VLM PAPERS FROM 2025+ (Top 20 by citations)")
    print("=" * 80)

    for i, paper_data in enumerate(all_papers_data[:20], 1):
        print(format_paper(paper_data['paper'], i, paper_data.get('student_info')))

    # Save results to JSON
    output_file = "vlm_papers_2025.json"
    student_papers_file = "vlm_papers_with_students.json"

    with open(output_file, 'w') as f:
        json.dump([p['paper'] for p in all_papers_data[:30]], f, indent=2)

    with open(student_papers_file, 'w') as f:
        json.dump([
            {
                'paper': p['paper'],
                'student_authors': p['student_info']
            } for p in papers_with_students
        ], f, indent=2)

    print(f"\n{'=' * 80}")
    print(f"All papers saved to: {output_file}")
    print(f"Papers with potential students saved to: {student_papers_file}")
    print(f"\nNote: Student detection uses heuristics (publication count, h-index,")
    print(f"affiliations) and may not be 100% accurate. Manual verification recommended.")
    print(f"{'=' * 80}")


if __name__ == "__main__":
    main()
