import re

STRONG_VERBS = {
    "achieved", "architected", "automated", "built", "consolidated", "delivered",
    "designed", "developed", "drove", "eliminated", "engineered", "established",
    "executed", "expanded", "generated", "grew", "implemented", "improved",
    "increased", "integrated", "launched", "led", "managed", "migrated",
    "negotiated", "optimized", "orchestrated", "owned", "pioneered", "reduced",
    "refactored", "resolved", "revamped", "scaled", "secured", "spearheaded",
    "streamlined", "strengthened", "transformed", "upgraded",
}

WEAK_VERBS = {
    "helped", "assisted", "participated", "contributed", "worked", "supported",
    "was responsible for", "handled", "involved", "utilized", "did", "made",
}

PASSIVE_PATTERNS = [
    r"\bwas\s+\w+ed\b", r"\bwere\s+\w+ed\b", r"\bbeen\s+\w+ed\b",
    r"\bis\s+\w+ed\b", r"\bare\s+\w+ed\b",
]

VAGUE_PHRASES = [
    "various", "several", "many", "some", "etc", "and more", "stuff",
    "things", "responsibilities included", "responsible for", "duties included",
    "worked on", "helped with", "involved in", "day-to-day",
]

METRIC_PATTERN = r"\d+[%xX]|\$[\d,]+|\d+\s*(?:users|clients|customers|projects|teams|servers|endpoints|requests|transactions|records|hours|days|weeks|months)"

VERB_UPGRADES = {
    "helped": "drove", "assisted": "led", "worked on": "delivered",
    "handled": "managed", "utilized": "leveraged", "did": "executed",
    "made": "built", "participated": "spearheaded", "supported": "enabled",
    "contributed": "delivered", "was responsible for": "owned",
    "involved in": "orchestrated",
}


def _extract_bullets(resume_text):
    lines = resume_text.strip().split("\n")
    bullets = []
    for line in lines:
        cleaned = re.sub(r"^[\s•\-\*·▪►]+", "", line).strip()
        if len(cleaned) > 15:
            bullets.append(cleaned)
    return bullets


def _has_metrics(text):
    return bool(re.search(METRIC_PATTERN, text, re.IGNORECASE))


def _has_passive_voice(text):
    return any(re.search(p, text, re.IGNORECASE) for p in PASSIVE_PATTERNS)


def _starts_with_strong_verb(text):
    first_word = text.split()[0].lower().rstrip("ed,s")
    return first_word in STRONG_VERBS or first_word.rstrip("d") in STRONG_VERBS


def _find_weak_verbs(text):
    text_lower = text.lower()
    return [v for v in WEAK_VERBS if v in text_lower]


def _find_vague_phrases(text):
    text_lower = text.lower()
    return [p for p in VAGUE_PHRASES if p in text_lower]


def _score_bullet(text):
    score = 50
    if _starts_with_strong_verb(text):
        score += 15
    else:
        score -= 10
    if _has_metrics(text):
        score += 20
    else:
        score -= 10
    if _has_passive_voice(text):
        score -= 15
    weak = _find_weak_verbs(text)
    score -= len(weak) * 8
    vague = _find_vague_phrases(text)
    score -= len(vague) * 5
    word_count = len(text.split())
    if 10 <= word_count <= 25:
        score += 5
    elif word_count < 6:
        score -= 10
    elif word_count > 35:
        score -= 5
    if any(c in text for c in "()$%"):
        score += 3
    return max(0, min(100, score))


def _detect_issues(text):
    issues = []
    if not _starts_with_strong_verb(text):
        issues.append("Does not start with a strong action verb")
    if not _has_metrics(text):
        issues.append("Missing quantifiable metrics or results")
    if _has_passive_voice(text):
        issues.append("Contains passive voice")
    for v in _find_weak_verbs(text):
        issues.append(f"Weak verb: '{v}'")
    for p in _find_vague_phrases(text):
        issues.append(f"Vague phrase: '{p}'")
    word_count = len(text.split())
    if word_count < 6:
        issues.append("Too short — lacks detail")
    elif word_count > 35:
        issues.append("Too long — consider splitting")
    return issues


def _improve_bullet(text, issues):
    improved = text
    for weak, strong in VERB_UPGRADES.items():
        pattern = re.compile(re.escape(weak), re.IGNORECASE)
        if pattern.search(improved):
            improved = pattern.sub(strong.capitalize() if improved.lower().startswith(weak) else strong, improved, count=1)
            break

    if not _starts_with_strong_verb(improved):
        words = improved.split()
        if words:
            first = words[0].lower().rstrip("edsing")
            if first not in STRONG_VERBS:
                improved = "Developed " + improved[0].lower() + improved[1:]

    if not _has_metrics(improved):
        if "team" in improved.lower():
            improved = improved.rstrip(".") + ", resulting in 20% efficiency improvement."
        elif "system" in improved.lower() or "application" in improved.lower():
            improved = improved.rstrip(".") + ", serving 10K+ users."
        elif "process" in improved.lower():
            improved = improved.rstrip(".") + ", reducing turnaround time by 30%."
        else:
            improved = improved.rstrip(".") + ", improving outcomes by 25%."

    if not improved.endswith("."):
        improved += "."

    return improved


def analyze_bullets(resume_text):
    bullets = _extract_bullets(resume_text)
    results = []
    for bullet in bullets:
        issues = _detect_issues(bullet)
        score = _score_bullet(bullet)
        improved = _improve_bullet(bullet, issues) if issues else bullet
        results.append({
            "original": bullet,
            "improved": improved,
            "score": score,
            "issues": issues,
        })
    results.sort(key=lambda r: r["score"])
    return results
