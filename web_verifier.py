import requests
from bs4 import BeautifulSoup
from urllib.parse import quote
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
from difflib import SequenceMatcher


# =========================================================
# SEARCH CURRENT NEWS
# =========================================================

def search_news(query):

    url = (
        "https://news.google.com/rss/search?"
        "q=" + quote(query) +
        "&hl=en-IN&gl=IN&ceid=IN:en"
    )

    try:

        response = requests.get(
            url,
            timeout=10,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.content,
            "xml"
        )

        results = []

        for item in soup.find_all("item")[:10]:

            title = item.find("title")
            link = item.find("link")
            pub_date = item.find("pubDate")
            source = item.find("source")

            results.append({
                "title": title.text.strip() if title else "",
                "link": link.text.strip() if link else "",
                "date": pub_date.text.strip() if pub_date else "",
                "source": source.text.strip() if source else ""
            })

        return results

    except requests.RequestException as error:

        print("Search error:", error)

        return []


# =========================================================
# TEXT NORMALIZATION
# =========================================================

def normalize_text(text):

    text = text.lower()

    replacements = {

        "laid off": "layoff",
        "layoffs": "layoff",
        "lay off": "layoff",
        "job cuts": "layoff",
        "job cut": "layoff",
        "workforce reduction": "layoff",
        "staff cuts": "layoff",
        "employee cuts": "layoff",

        "employees": "employee",
        "workers": "employee",
        "staff": "employee",

        "developed": "develop",
        "developing": "develop",
        "develops": "develop",

        "researchers": "researcher",
        "scientists": "scientist",

        "improved": "improve",
        "improving": "improve",

        "faster charging": "fast charging",
        "quick charging": "fast charging",

        "energy storage": "energystorage",
        "energy density": "energydensity"
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    ).strip()

    return text


# =========================================================
# KEYWORDS
# =========================================================

def get_keywords(text):

    normalized = normalize_text(text)

    stop_words = {
        "the", "a", "an",
        "is", "are", "was", "were",
        "does", "do", "did",
        "has", "have", "had",
        "this", "that", "these", "those",
        "what", "when", "where", "why", "how",
        "and", "or", "of", "to",
        "in", "on", "for", "with",
        "from", "by", "about",
        "as", "it", "its"
    }

    words = normalized.split()

    keywords = []

    for word in words:

        if word not in stop_words and len(word) >= 3:
            keywords.append(word)

    return set(keywords)


# =========================================================
# SIMILARITY
# =========================================================

def calculate_similarity(
    claim,
    article_title
):

    claim_normalized = normalize_text(
        claim
    )

    title_normalized = normalize_text(
        article_title
    )

    documents = [
        claim_normalized,
        title_normalized
    ]

    try:

        vectorizer = TfidfVectorizer(
            stop_words="english",
            ngram_range=(1, 2)
        )

        matrix = vectorizer.fit_transform(
            documents
        )

        similarity = cosine_similarity(
            matrix[0:1],
            matrix[1:2]
        )[0][0]

    except ValueError:

        similarity = 0


    # =====================================================
    # KEYWORD OVERLAP
    # =====================================================

    claim_keywords = get_keywords(claim)

    title_keywords = get_keywords(
        article_title
    )

    if claim_keywords:

        common_words = (
            claim_keywords.intersection(
                title_keywords
            )
        )

        keyword_score = (
            len(common_words) /
            len(claim_keywords)
        )

    else:

        keyword_score = 0


    # =====================================================
    # SEQUENCE SIMILARITY
    # =====================================================

    sequence_score = SequenceMatcher(
        None,
        claim_normalized,
        title_normalized
    ).ratio()


    # =====================================================
    # COMBINED SCORE
    # =====================================================

    combined_score = (
        similarity * 0.50 +
        keyword_score * 0.35 +
        sequence_score * 0.15
    )

    return min(
        combined_score,
        1.0
    )


# =========================================================
# EVIDENCE CLASSIFICATION
# =========================================================

def classify_evidence(
    claim,
    article_title,
    similarity
):

    claim_keywords = get_keywords(
        claim
    )

    title_keywords = get_keywords(
        article_title
    )

    common_words = (
        claim_keywords.intersection(
            title_keywords
        )
    )

    overlap_count = len(
        common_words
    )


    # Strong direct match
    if similarity >= 0.35:

        return "SUPPORTING"


    # Several important words match
    if (
        overlap_count >= 2
        and
        similarity >= 0.15
    ):

        return "SUPPORTING"


    # Moderate relationship
    if similarity >= 0.15:

        return "RELATED"


    if overlap_count >= 1:

        return "RELATED"


    return "UNCLEAR"


# =========================================================
# SOURCE RELIABILITY
# =========================================================

def get_source_score(source):

    source = source.lower()

    highly_trusted = [

        "reuters",
        "associated press",
        "bbc",
        "nature",
        "science",
        "nasa",
        "who",
        "nih",
        "pib",
        "the hindu",
        "the indian express",
        "the guardian",
        "npr",
        "al jazeera",
        "dw"
    ]

    moderate_sources = [

        "times of india",
        "economictimes",
        "economic times",
        "moneycontrol",
        "ndtv",
        "india today",
        "news18",
        "cnbc",
        "forbes",
        "livemint"
    ]


    for trusted in highly_trusted:

        if trusted in source:

            return 1.0


    for moderate in moderate_sources:

        if moderate in source:

            return 0.8


    return 0.6


# =========================================================
# EVIDENCE SCORE
# =========================================================

def calculate_evidence_score(
    sources
):

    if not sources:

        return 0


    total_score = 0


    for source in sources:

        similarity = (
            source["similarity"] / 100
        )

        reliability = (
            source["reliability"]
        )

        evidence = source["evidence"]


        if evidence == "SUPPORTING":

            evidence_weight = 1.0

        elif evidence == "RELATED":

            evidence_weight = 0.4

        else:

            evidence_weight = 0.0


        source_score = (

            similarity * 0.50 +

            reliability * 0.20 +

            evidence_weight * 0.30

        )

        total_score += source_score


    average_score = (
        total_score /
        len(sources)
    )


    return round(
        average_score * 100,
        2
    )


# =========================================================
# FINAL VERDICT
# =========================================================

def get_final_verdict(
    evidence_score,
    supporting,
    related,
    unclear,
    trusted_supporting
):

    total = (
        supporting +
        related +
        unclear
    )


    if total == 0:

        return (
            "UNCERTAIN",
            "No reliable web evidence was found for this claim."
        )


    support_ratio = (
        supporting / total
    )


    # =====================================================
    # STRONG REAL NEWS
    # =====================================================

    if (
        trusted_supporting >= 3
        and
        supporting >= 4
        and
        evidence_score >= 35
    ):

        return (
            "LIKELY REAL",
            "Multiple reliable news sources directly support this claim."
        )


    # =====================================================
    # GOOD REAL EVIDENCE
    # =====================================================

    if (
        supporting >= 4
        and
        evidence_score >= 30
    ):

        return (
            "LIKELY REAL",
            "Several sources provide strong supporting evidence for this claim."
        )


    # =====================================================
    # POSSIBLY REAL
    # =====================================================

    if (
        supporting >= 2
        and
        evidence_score >= 25
    ):

        return (
            "POSSIBLY REAL",
            "Some current sources support the claim, but additional verification is recommended."
        )


    # =====================================================
    # RELATED BUT NOT CONFIRMED
    # =====================================================

    if (
        related >= 3
        and
        supporting < 2
    ):

        return (
            "NEEDS VERIFICATION",
            "The sources are related to the claim, but they do not provide enough direct evidence."
        )


    # =====================================================
    # VERY LITTLE EVIDENCE
    # =====================================================

    if supporting == 0:

        return (
            "UNCERTAIN",
            "No direct supporting evidence was found among the available sources."
        )


    return (
        "NEEDS VERIFICATION",
        "The available web evidence is mixed or insufficient."
    )


# =========================================================
# MAIN VERIFICATION FUNCTION
# =========================================================

def verify_news(news_text):

    results = search_news(
        news_text
    )


    if not results:

        return {

            "status": "NO SOURCES",

            "message":
                "No recent sources were found.",

            "sources": [],

            "supporting": 0,

            "related": 0,

            "unclear": 0,

            "trusted_supporting": 0,

            "evidence_score": 0,

            "final_verdict":
                "UNCERTAIN",

            "verdict_message":
                "No web evidence was found."
        }


    supporting = 0
    related = 0
    unclear = 0

    trusted_supporting = 0

    verified_sources = []


    # =====================================================
    # ANALYZE SOURCES
    # =====================================================

    for result in results:

        similarity = calculate_similarity(
            news_text,
            result["title"]
        )


        evidence = classify_evidence(
            news_text,
            result["title"],
            similarity
        )


        reliability = get_source_score(
            result["source"]
        )


        # =================================================
        # COUNT EVIDENCE
        # =================================================

        if evidence == "SUPPORTING":

            supporting += 1

            if reliability >= 0.8:

                trusted_supporting += 1


        elif evidence == "RELATED":

            related += 1


        else:

            unclear += 1


        result["similarity"] = round(
            similarity * 100,
            2
        )


        result["evidence"] = evidence


        result["reliability"] = reliability


        verified_sources.append(
            result
        )


    # =====================================================
    # EVIDENCE SCORE
    # =====================================================

    evidence_score = calculate_evidence_score(
        verified_sources
    )


    # =====================================================
    # FINAL VERDICT
    # =====================================================

    verdict, verdict_message = (
        get_final_verdict(
            evidence_score,
            supporting,
            related,
            unclear,
            trusted_supporting
        )
    )


    # =====================================================
    # RETURN
    # =====================================================

    return {

        "status":
            "ANALYSIS COMPLETE",

        "message":
            f"Analyzed {len(verified_sources)} sources.",

        "sources":
            verified_sources,

        "supporting":
            supporting,

        "related":
            related,

        "unclear":
            unclear,

        "trusted_supporting":
            trusted_supporting,

        "evidence_score":
            evidence_score,

        "final_verdict":
            verdict,

        "verdict_message":
            verdict_message
    }