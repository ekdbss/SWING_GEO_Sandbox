from dataclasses import dataclass

from framework.recommendations import recommendations_for_rule
from framework.rules import DEFAULT_RULES, DIMENSION_WEIGHTS, FrameworkRule
from utils.text_analysis import analyze_text


@dataclass
class RuleResult:
    rule_id: str
    title: str
    dimension: str
    status: str
    score: int
    evidence: str
    recommendation: str


@dataclass
class EvaluationResult:
    overall_score: int
    dimension_scores: dict[str, int]
    rule_results: list[RuleResult]
    features: dict
    summary: str


def clamp(value: float, low: int = 0, high: int = 100) -> int:
    return max(low, min(high, round(value)))


def status_from_score(score: int) -> str:
    if score >= 75:
        return "pass"
    if score >= 50:
        return "warn"
    return "fail"


def evaluate_rule(rule: FrameworkRule, title: str, body: str, features: dict) -> RuleResult:
    if rule.id == "R1":
        score = clamp(25 + min(features["title_length"] * 4, 45) + (15 if features["body_length"] > 180 else 0))
        evidence = f"제목 길이 {features['title_length']}자, 본문 길이 {features['body_length']}자"
    elif rule.id == "R2":
        score = clamp(35 + features["heading_count"] * 22 + min(features["bullet_count"] * 5, 20))
        evidence = f"소제목 {features['heading_count']}개, 목록 항목 {features['bullet_count']}개"
    elif rule.id == "R3":
        score = clamp(
            25
            + features["url_count"] * 25
            + min(features["number_count"] * 6, 24)
            + features["evidence_term_count"] * 12
        )
        evidence = (
            f"링크 {features['url_count']}개, 수치 {features['number_count']}개, "
            f"근거 표현 {features['evidence_term_count']}개"
        )
    elif rule.id == "R4":
        diversity = features["lexical_diversity"]
        score = clamp(72 + (1 - abs(diversity - 0.55)) * 24 - max(0, diversity - 0.8) * 40)
        evidence = f"주요 용어 다양도 {diversity:.2f}, 반복 핵심어 {len(features['top_terms'])}개"
    elif rule.id == "R5":
        score = features["paragraph_focus_score"]
        evidence = f"문단 {features['paragraph_count']}개, 문장 {features['sentence_count']}개"
    elif rule.id == "R6":
        if features["time_sensitive_count"] == 0:
            score = 72 if features["date_count"] == 0 else 82
            evidence = "시간 민감 표현이 적어 날짜 필요성이 낮게 감지됨"
        else:
            score = clamp(35 + features["date_count"] * 35 + features["time_sensitive_count"] * 5)
            evidence = f"시간 민감 표현 {features['time_sensitive_count']}개, 날짜 {features['date_count']}개"
    elif rule.id == "R7":
        score = clamp(30 + features["faq_signal_count"] * 22 + min(features["heading_count"] * 5, 15))
        evidence = f"질문/FAQ 신호 {features['faq_signal_count']}개"
    else:
        score = 50
        evidence = "임시 평가 기준"

    recommendations = recommendations_for_rule(rule.id)
    return RuleResult(
        rule_id=rule.id,
        title=rule.title,
        dimension=rule.dimension,
        status=status_from_score(score),
        score=score,
        evidence=evidence,
        recommendation=recommendations[0],
    )


def calculate_dimension_scores(rule_results: list[RuleResult], features: dict) -> dict[str, int]:
    grouped: dict[str, list[int]] = {}
    for result in rule_results:
        grouped.setdefault(result.dimension, []).append(result.score)

    scores = {
        "Clarity": clamp(sum(grouped.get("Clarity", [55])) / len(grouped.get("Clarity", [55]))),
        "Structure": clamp(sum(grouped.get("Structure", [55])) / len(grouped.get("Structure", [55]))),
        "Credibility": clamp(sum(grouped.get("Credibility", [55])) / len(grouped.get("Credibility", [55]))),
        "Consistency": clamp(sum(grouped.get("Consistency", [55])) / len(grouped.get("Consistency", [55]))),
        "Freshness": clamp(sum(grouped.get("Freshness", [55])) / len(grouped.get("Freshness", [55]))),
        "Semantic Richness": clamp(sum(grouped.get("Semantic Richness", [55])) / len(grouped.get("Semantic Richness", [55]))),
    }

    if features["body_length"] > 500 and features["heading_count"] >= 2:
        scores["Structure"] = clamp(scores["Structure"] + 6)
    if features["faq_signal_count"] >= 3:
        scores["Semantic Richness"] = clamp(scores["Semantic Richness"] + 8)
    if features["url_count"] == 0 and features["evidence_term_count"] == 0:
        scores["Credibility"] = clamp(scores["Credibility"] - 10)
    return scores


def weighted_overall_score(dimension_scores: dict[str, int]) -> int:
    return clamp(
        sum(dimension_scores[name] * weight for name, weight in DIMENSION_WEIGHTS.items())
        / sum(DIMENSION_WEIGHTS.values())
    )


def summarize_result(overall: int, dimension_scores: dict[str, int]) -> str:
    strongest = max(dimension_scores, key=dimension_scores.get)
    weakest = min(dimension_scores, key=dimension_scores.get)
    if overall >= 85:
        level = "현재 더미 기준에서는 매우 탄탄한 콘텐츠입니다."
    elif overall >= 70:
        level = "기본 구조는 갖추었지만 일부 보강 여지가 있습니다."
    elif overall >= 50:
        level = "핵심 정보는 보이지만 Framework 관점의 정리가 더 필요합니다."
    else:
        level = "교육용 평가 기준에서 여러 핵심 단서가 부족하게 나타났습니다."
    return f"{level} 가장 강한 항목은 {strongest}, 우선 보완할 항목은 {weakest}입니다."


def evaluate_content(title: str, body: str, rules: list[FrameworkRule] | None = None) -> EvaluationResult:
    active_rules = rules or DEFAULT_RULES
    features = analyze_text(title, body)
    rule_results = [evaluate_rule(rule, title, body, features) for rule in active_rules]
    dimension_scores = calculate_dimension_scores(rule_results, features)
    overall_score = weighted_overall_score(dimension_scores)
    summary = summarize_result(overall_score, dimension_scores)
    return EvaluationResult(
        overall_score=overall_score,
        dimension_scores=dimension_scores,
        rule_results=rule_results,
        features=features,
        summary=summary,
    )

