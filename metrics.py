"""
Chunking-independent metrics for retrieval evaluation.

This module provides evaluation strategies:
1. FlexBench: All golden spans must have any intersection with retrieved results
"""

from typing import List, Dict

def flex_bench(data: List[Dict]) -> int:
    """
    Count queries where ALL golden spans have ANY intersection with retrieved results.
    
    Args:
        data: List of dictionaries with keys:
            - query: str - The search query
            - golden_spans: List[str] - Ground truth relevant spans
            - retrieve_results: List[str] - Retrieved text chunks
    
    Returns:
        int: Count of queries where all golden spans intersect with results
    """
    score = 0
    
    for item in data:
        golden_spans = item["golden_spans"]
        retrieve_results = item["retrieve_results"]
        
        # Check if all golden spans have any intersection with at least one result
        all_spans_intersect = True
        for span in golden_spans:
            span_intersects = False
            for result in retrieve_results:
                # Check for any intersection:
                # 1. Full containment (span in result OR result in span)
                # 2. Partial overlap (any common words/substrings)
                if span in result or result in span or _has_word_overlap(span, result):
                    span_intersects = True
                    break
            
            if not span_intersects:
                all_spans_intersect = False
                break
        
        if all_spans_intersect:
            score += 1
    
    return score


def _has_word_overlap(text1: str, text2: str, coverage_threshold: float = 0.4) -> bool:
    """
    Check if text2 covers at least coverage_threshold of text1's words.
    
    Args:
        text1: Golden span (reference text)
        text2: Retrieved chunk (text to check coverage)
    
    Returns:
        bool: True if text2 covers coverage_threshold+ of text1's words
    """
    # Simple word-level tokenization
    words1 = set(text1.split())
    words2 = set(text2.split())
    
    # Calculate coverage percentage
    overlap = words1 & words2
    coverage = len(overlap) / len(words1) if len(words1) > 0 else 0
    
    return coverage >= coverage_threshold

