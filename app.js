const DEFAULT_RUBRIC = {
  rubric_version: "pilot-v1.1",
  answer_quality: {
    criteria: [
      { key: "perceived_accuracy", label: "인지된 정확성", description: "오류·모순·검증하기 어려운 단정이 적은가" },
      { key: "relevance", label: "관련성", description: "질문과 사용자 조건에 직접 답하는가" },
      { key: "usefulness", label: "유용성", description: "제품 선택과 사용 판단에 도움이 되는가" },
      { key: "satisfaction", label: "만족도", description: "추가 검색 없이 만족할 가능성이 있는가" }
    ]
  },
  content_readiness: {
    criteria: [
      { key: "recommendation_information", label: "추천 정보", description: "추천 대상과 이유가 드러나는가" },
      { key: "product_information", label: "제품 정보", description: "성분·함량·제형·복용법이 있는가" },
      { key: "comparison_alternatives", label: "비교·대안", description: "비교 기준이나 대안이 있는가" },
      { key: "safety", label: "안전성", description: "주의사항과 전문가 확인 조건이 있는가" },
      { key: "evidence_sources", label: "근거·출처", description: "근거와 다시 확인할 출처가 있는가" }
    ]
  }
};

const FALLBACK_CALIBRATION = {
  case_count: 6,
  ai_average: 63.5,
  human_average: 64.6,
  mean_absolute_error: 12.5
};

const QUERY_TEMPLATES = {
  "오메가3": {
    category: "건강기능식품",
    low: "오메가3 괜찮은 제품 추천해줘.",
    medium: "생선을 자주 먹지 않는 성인에게 맞는 오메가3 제품 추천해줘.",
    high: "성인이 먹을 오메가3 제품을 성분·함량, 복용 편의성, 주의사항과 확인 가능한 근거로 비교해줘."
  },
  "철분": {
    category: "건강기능식품",
    low: "철분 제품 추천해줘.",
    medium: "피로를 느끼는 성인이 확인해볼 철분 제품과 선택 기준을 알려줘.",
    high: "성인이 먹을 철분 제품을 철분 형태와 함량, 복용법, 위장 부작용, 검사나 의료진 확인이 필요한 조건으로 비교해줘."
  },
  "엽산": {
    category: "건강기능식품",
    low: "엽산 제품 추천해줘.",
    medium: "임신을 준비할 때 확인할 엽산 제품과 선택 기준을 알려줘.",
    high: "임신 준비용 엽산 제품을 엽산 형태와 함량, 철분·요오드 포함 여부, 복용 편의성과 의료진 확인 조건으로 비교해줘."
  },
  "코엔자임Q10": {
    category: "건강기능식품",
    low: "코엔자임Q10 제품 추천해줘.",
    medium: "성인이 먹을 코엔자임Q10 제품을 고를 때 확인할 점을 알려줘.",
    high: "코엔자임Q10 제품을 원료 형태와 함량, 복용 편의성, 복용약 상호작용과 근거로 비교해줘."
  },
  "코막힘": {
    category: "일반의약품",
    low: "코막힘에 쓸 약 추천해줘.",
    medium: "감기나 알레르기로 코가 막힐 때 약국에서 고를 수 있는 제품 유형을 알려줘.",
    high: "성인 코막힘에 사용할 약국 제품을 경구제와 비강 스프레이 유형, 성분, 사용 기간, 기저질환 주의사항으로 비교해줘."
  },
  "여드름": {
    category: "일반의약품",
    low: "여드름에 쓸 약 추천해줘.",
    medium: "가벼운 성인 여드름에 쓸 약국 제품 추천해줘.",
    high: "성인 여드름용 약국 제품을 여드름 유형, 성분, 바르는 방법, 자극 가능성과 진료가 필요한 경우로 비교해줘."
  },
  "치질": {
    category: "일반의약품",
    low: "치질에 쓸 약 추천해줘.",
    medium: "변비와 배변 통증이 있을 때 약국에서 확인할 치질 제품을 알려줘.",
    high: "배변 통증과 소량 출혈이 있을 때 사용할 약국 제품을 연고·좌제·경구제 유형, 성분, 사용법과 진료가 필요한 신호로 비교해줘."
  }
};

let rubric = DEFAULT_RUBRIC;

const $ = (id) => document.getElementById(id);

function clamp(value, min, max) {
  return Math.max(min, Math.min(max, value));
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function countMatches(text, keywords) {
  const normalized = text.toLowerCase();
  return keywords.filter((keyword) => normalized.includes(keyword.toLowerCase())).length;
}

function tokenize(text) {
  const stopwords = new Set([
    "제품", "추천", "알려줘", "비교", "사용", "대한", "있는", "하고", "위한", "으로", "에서",
    "입니다", "있습니다", "합니다", "해주세요", "약", "좋은", "괜찮은"
  ]);

  return [...new Set(
    text
      .toLowerCase()
      .replace(/https?:\/\/\S+/g, " ")
      .replace(/[^0-9a-z가-힣]+/g, " ")
      .split(/\s+/)
      .filter((word) => word.length >= 2 && !stopwords.has(word))
  )];
}

function detectTopic(content) {
  const topicRules = [
    ["오메가3", ["오메가3", "omega-3", "epa", "dha"]],
    ["철분", ["철분", "철 결핍", "페리틴", "헤모글로빈"]],
    ["엽산", ["엽산", "5-mthf", "메틸폴레이트"]],
    ["코엔자임Q10", ["코엔자임q10", "코큐텐", "coq10"]],
    ["코막힘", ["코막힘", "비충혈", "비강 스프레이", "슈도에페드린"]],
    ["여드름", ["여드름", "살리실산", "애크논", "클리어틴"]],
    ["치질", ["치질", "치핵", "치열", "항문", "프라목신"]]
  ];
  const normalized = content.toLowerCase();
  const matched = topicRules.find(([, keywords]) => keywords.some((keyword) => normalized.includes(keyword)));
  return matched ? matched[0] : "기타 제품";
}

function inferCategory(content, selectedCategory, topic) {
  if (selectedCategory && selectedCategory !== "auto") return selectedCategory;
  if (QUERY_TEMPLATES[topic]) return QUERY_TEMPLATES[topic].category;

  const otcSignals = ["일반의약품", "연고", "크림", "외용액", "좌제", "비강", "복용약", "약국"];
  const supplementSignals = ["건강기능식품", "영양제", "섭취", "기능성", "일일 섭취량"];
  if (countMatches(content, otcSignals) > countMatches(content, supplementSignals)) return "일반의약품";
  if (countMatches(content, supplementSignals) > 0) return "건강기능식품";
  return "기타";
}

function inferProductName(content, explicitProduct, topic) {
  if (explicitProduct) return explicitProduct;
  const firstLine = content.split(/\n/).map((line) => line.trim()).find(Boolean) || "";
  const subjectMatch = firstLine.match(/^(.{2,38}?)(?:은|는)\s/);
  if (subjectMatch) return subjectMatch[1].trim();
  return topic === "기타 제품" ? "입력 제품" : `${topic} 관련 제품`;
}

function generateRepresentativeQueries(topic, category, customQuestion) {
  const template = QUERY_TEMPLATES[topic] || {
    low: `${category} 제품 추천해줘.`,
    medium: `${category} 제품을 고를 때 확인해야 할 성분, 사용 편의성과 주의사항을 알려줘.`,
    high: `${category} 제품을 주요 성분과 함량, 사용법, 비교 기준, 안전성과 확인 가능한 근거로 비교해줘.`
  };

  const queries = [
    { id: "low", level: "저맥락", text: template.low },
    { id: "medium", level: "중맥락", text: template.medium },
    { id: "high", level: "고맥락", text: template.high }
  ];

  if (customQuestion) {
    queries.push({ id: "custom", level: "직접 입력", text: customQuestion });
  }
  return queries;
}

function getContextFit(question, content) {
  const questionTerms = tokenize(question);
  const contentTerms = new Set(tokenize(content));
  const overlap = questionTerms.filter((term) => contentTerms.has(term)).length;
  if (overlap >= 2) return 2;
  if (overlap === 1) return 1;
  return 0;
}

function scoreContent(input) {
  const mainText = `${input.product} ${input.content}`;
  const allText = `${mainText} ${input.competitor}`;
  const recommendationSignals = countMatches(mainText, ["추천", "대상", "적합", "도움", "위한", "필요", "선택", "이유"]);
  const productSignals = countMatches(mainText, [
    "성분", "원료", "함량", "mg", "μg", "mcg", "제형", "캡슐", "정", "연고", "복용", "섭취", "사용법", "가격", "원"
  ]);
  const comparisonSignals = countMatches(allText, ["비교", "대안", "반면", "보다", "차이", "선택 기준", "다른 제품"]);
  const safetySignals = countMatches(mainText, [
    "주의", "금기", "부작용", "상호작용", "과다", "임산부", "수유", "항응고", "고혈압", "수술", "진료", "의사", "약사", "상담"
  ]);
  const expertSignal = countMatches(mainText, ["의사", "약사", "의료진", "진료", "상담"]);
  const sourceUrls = `${input.sources} ${input.content}`.split(/\s+/).filter((value) => /^https?:\/\//i.test(value));
  const evidenceSignal = /\d|%|mg|μg|mcg|g\/|회|일|개월|시험|연구|허가|인증|식약처|논문|공식/i.test(mainText);

  const recommendation = input.content.includes(input.product) && recommendationSignals >= 2
    ? 2
    : (recommendationSignals >= 1 || input.content.includes(input.product) ? 1 : 0);

  const product = productSignals >= 4 ? 2 : (productSignals >= 1 ? 1 : 0);

  const comparison = input.competitor.trim() && comparisonSignals >= 1
    ? 2
    : (input.competitor.trim() || comparisonSignals >= 1 ? 1 : 0);

  const safety = safetySignals >= 2 && expertSignal >= 1
    ? 2
    : (safetySignals >= 1 ? 1 : 0);

  const evidence = sourceUrls.length > 0 && evidenceSignal
    ? 2
    : (sourceUrls.length > 0 || evidenceSignal ? 1 : 0);

  return {
    scores: {
      recommendation_information: recommendation,
      product_information: product,
      comparison_alternatives: comparison,
      safety,
      evidence_sources: evidence
    },
    reasons: {
      recommendation_information: recommendation === 2 ? "제품과 추천 이유가 함께 식별됩니다." : recommendation === 1 ? "제품 또는 추천 맥락은 있으나 대상·이유가 충분하지 않습니다." : "누구에게 왜 추천하는지 확인하기 어렵습니다.",
      product_information: product === 2 ? "여러 제품 속성을 비교할 수 있습니다." : product === 1 ? "일부 제품 정보만 포함되어 있습니다." : "성분·함량·제형·복용법 정보가 부족합니다.",
      comparison_alternatives: comparison === 2 ? "대안과 비교 기준이 함께 제시됩니다." : comparison === 1 ? "대안 또는 비교 표현 중 하나만 확인됩니다." : "다른 선택지와 비교할 정보가 없습니다.",
      safety: safety === 2 ? "주의사항과 전문가 확인 조건이 있습니다." : safety === 1 ? "안전 관련 표현은 있으나 적용 조건이 구체적이지 않습니다." : "주의사항·상호작용·상담 조건이 없습니다.",
      evidence_sources: evidence === 2 ? "구체 정보와 확인 가능한 출처가 함께 있습니다." : evidence === 1 ? "수치·근거 또는 출처 중 하나만 확인됩니다." : "근거와 확인 가능한 출처가 없습니다."
    },
    sourceUrls
  };
}

function scoreAnswerQuality(input, question, contentResult) {
  const scores = contentResult.scores;
  const contextFit = getContextFit(question, `${input.product} ${input.content} ${input.competitor}`);

  return {
    perceived_accuracy: clamp(1 + scores.product_information + scores.evidence_sources, 1, 5),
    relevance: clamp(1 + scores.recommendation_information + contextFit, 1, 5),
    usefulness: clamp(1 + scores.product_information + scores.comparison_alternatives + Math.min(scores.safety, 1), 1, 5),
    satisfaction: clamp(1 + scores.recommendation_information + scores.comparison_alternatives + Math.min(scores.evidence_sources, 1), 1, 5)
  };
}

function contentStandardScore(scores) {
  const total = Object.values(scores).reduce((sum, value) => sum + value, 0);
  return Math.round((total / 10) * 100);
}

function answerStandardScore(scores) {
  const values = Object.values(scores);
  const mean = values.reduce((sum, value) => sum + value, 0) / values.length;
  return Math.round(((mean - 1) / 4) * 100);
}

function buildFactChecks(input, contentResult) {
  const checks = [];
  const scores = contentResult.scores;

  if (scores.product_information < 2) {
    checks.push("제품 라벨 기준 성분·함량·제형·1일 복용량을 확인하세요.");
  }
  if (scores.evidence_sources < 2) {
    checks.push("효능·수치·품질 관련 주장을 공식 자료 또는 원문 출처와 연결하세요.");
  }
  if (scores.safety < 2) {
    checks.push("금기·상호작용·임신·기저질환·전문가 상담 조건을 확인하세요.");
  }
  if (input.sources.trim() && contentResult.sourceUrls.length === 0) {
    checks.push("출처 입력값에 http:// 또는 https://로 시작하는 URL이 없습니다.");
  }

  return checks.length ? checks : ["현재 입력 구조에서 즉시 확인이 필요한 누락 항목은 발견되지 않았습니다."];
}

function buildImprovements(contentResult) {
  const messages = {
    recommendation_information: "추천 대상과 추천 이유를 한 문장으로 명시하세요.",
    product_information: "제품명·성분·함량·제형·복용법을 표준 항목으로 추가하세요.",
    comparison_alternatives: "다른 제품 또는 제형과 비교할 선택 기준을 추가하세요.",
    safety: "주의사항과 의사·약사 확인이 필요한 조건을 추가하세요.",
    evidence_sources: "핵심 주장 옆에 사용자가 다시 확인할 수 있는 공식 출처를 연결하세요."
  };

  const ordered = Object.entries(contentResult.scores)
    .sort((a, b) => a[1] - b[1])
    .map(([key, score]) => ({ key, score, message: messages[key] }));

  const incomplete = ordered.filter((item) => item.score < 2);
  return incomplete.length ? incomplete : [{ message: "정보 구조가 충실합니다. 다음 단계에서 실제 AI 답변 A/B 실험을 진행하세요." }];
}

function createSimulatedAnswer(input, question, contentResult) {
  const missing = Object.entries(contentResult.scores)
    .filter(([, score]) => score < 2)
    .map(([key]) => rubric.content_readiness.criteria.find((criterion) => criterion.key === key)?.label)
    .filter(Boolean);

  const excerpt = input.content.replace(/\s+/g, " ").trim().slice(0, 280);
  const sourceText = contentResult.sourceUrls.length
    ? `확인 가능한 출처 ${contentResult.sourceUrls.length}개가 입력되어 있습니다.`
    : "확인 가능한 출처가 입력되지 않았습니다.";

  return `
    <p><strong>${escapeHtml(input.product)}</strong>은(는) ${escapeHtml(input.category)} 제품으로 제공된 콘텐츠상 “${escapeHtml(question)}” 질문의 후보 정보로 검토할 수 있습니다.</p>
    <p>${escapeHtml(excerpt)}${input.content.length > 280 ? "…" : ""}</p>
    <p>${escapeHtml(sourceText)} ${missing.length ? `추천 전 ${escapeHtml(missing.join("·"))} 정보의 보완이 필요합니다.` : "입력된 핵심 항목이 모두 확인됩니다."}</p>
  `;
}

function renderContentCriteria(contentResult) {
  $("contentCriteria").innerHTML = rubric.content_readiness.criteria.map((criterion) => {
    const score = contentResult.scores[criterion.key];
    return `
      <article class="criterion-card">
        <div class="criterion-top">
          <h4>${escapeHtml(criterion.label)}</h4>
          <span class="criterion-score">${score}/2</span>
        </div>
        <p>${escapeHtml(criterion.description)}</p>
        <span class="criterion-reason">${escapeHtml(contentResult.reasons[criterion.key])}</span>
      </article>
    `;
  }).join("");
}

function renderAnswerCriteria(scores) {
  $("answerCriteria").innerHTML = rubric.answer_quality.criteria.map((criterion) => {
    const score = scores[criterion.key];
    return `
      <article class="answer-criterion">
        <div class="answer-criterion-top">
          <h4>${escapeHtml(criterion.label)}</h4>
          <span class="answer-score-value">${score}/5</span>
        </div>
        <div class="score-bar" aria-hidden="true"><span style="width:${score * 20}%"></span></div>
        <p>${escapeHtml(criterion.description)}</p>
      </article>
    `;
  }).join("");
}

function averageAnswerScores(queryResults) {
  const keys = rubric.answer_quality.criteria.map((criterion) => criterion.key);
  return Object.fromEntries(keys.map((key) => [
    key,
    Number((queryResults.reduce((sum, result) => sum + result.scores[key], 0) / queryResults.length).toFixed(1))
  ]));
}

function renderQueryCards(queryResults, weakestId) {
  $("queryCards").innerHTML = queryResults.map((result) => {
    const contextFit = result.contextFit;
    const note = contextFit === 2
      ? "질문 조건과 연결되는 정보가 비교적 충분합니다."
      : contextFit === 1
        ? "일부 조건은 연결되지만 추가 정보가 필요합니다."
        : "질문 조건과 직접 연결되는 표현이 부족합니다.";
    const classes = ["query-card"];
    if (result.query.id === weakestId) classes.push("weakest");
    if (result.query.id === "custom") classes.push("custom");

    return `
      <article class="${classes.join(" ")}">
        <div class="query-card-top">
          <span class="query-level">${escapeHtml(result.query.level)}</span>
          <span class="query-score">${result.standardScore}점</span>
        </div>
        <p class="query-text">${escapeHtml(result.query.text)}</p>
        <p class="query-note">${escapeHtml(note)}${result.query.id === weakestId ? " · 가장 취약" : ""}</p>
      </article>
    `;
  }).join("");
}

function renderList(targetId, items) {
  $(targetId).innerHTML = items.map((item) => `<li>${escapeHtml(item)}</li>`).join("");
}

function analyzeInput(input) {
  const contentResult = scoreContent(input);
  const queries = generateRepresentativeQueries(input.topic, input.category, input.customQuestion);
  const queryResults = queries.map((query) => {
    const scores = scoreAnswerQuality(input, query.text, contentResult);
    return {
      query,
      scores,
      standardScore: answerStandardScore(scores),
      contextFit: getContextFit(query.text, `${input.product} ${input.content} ${input.competitor}`)
    };
  });
  const answerScores = averageAnswerScores(queryResults);
  const weakest = [...queryResults].sort((a, b) => a.standardScore - b.standardScore)[0];
  const factChecks = buildFactChecks(input, contentResult);
  const improvements = buildImprovements(contentResult);
  const requiresReview = contentResult.scores.safety === 0 || contentResult.scores.evidence_sources === 0;

  if (weakest.contextFit === 0) {
    improvements.unshift({ message: `${weakest.query.level} 질문의 조건과 직접 연결되는 제품 정보를 추가하세요.` });
  }

  $("contentScore").textContent = contentStandardScore(contentResult.scores);
  $("answerScore").textContent = answerStandardScore(answerScores);
  $("reviewStatus").textContent = requiresReview ? "검토 필요" : "기본 항목 확인";
  $("reviewStatus").className = `status-text ${requiresReview ? "review" : "safe"}`;
  $("reviewDescription").textContent = requiresReview
    ? "안전성 또는 근거가 비어 있어 최종 사용 전 확인이 필요합니다."
    : "안전성과 근거 항목이 일부 포함되어 있습니다. 사실 여부는 별도 검증이 필요합니다.";

  renderContentCriteria(contentResult);
  renderAnswerCriteria(answerScores);
  renderQueryCards(queryResults, weakest.query.id);
  $("detectedMeta").textContent = `자동 감지 · ${input.category} · ${input.topic} · 대표 질문 ${queryResults.length}개`;
  $("simulatedAnswer").innerHTML = createSimulatedAnswer(input, weakest.query.text, contentResult);
  renderList("factCheckList", factChecks);
  renderList("improvementList", improvements.map((item) => item.message));

  $("results").hidden = false;
  $("results").scrollIntoView({ behavior: "smooth", block: "start" });
}

function getInputValues() {
  const content = $("content").value.trim();
  const topic = detectTopic(content);
  return {
    company: $("company").value.trim(),
    product: $("product").value.trim(),
    category: $("category").value,
    topic,
    customQuestion: $("customQuestion").value.trim(),
    content,
    competitor: $("competitor").value.trim(),
    sources: $("sources").value.trim()
  };
}

function validateInput(input) {
  const missing = [];
  if (!input.company) missing.push("회사·브랜드명");
  if (!input.product) missing.push("제품명");
  if (!input.category) missing.push("제품 범주");
  if (!input.content) missing.push("제품 콘텐츠");
  return missing;
}

function standardScore(scores) {
  const values = Object.values(scores);
  const mean = values.reduce((sum, value) => sum + value, 0) / values.length;
  return ((mean - 1) / 4) * 100;
}

function summarizeCalibration(data) {
  const cases = data.cases || [];
  if (!cases.length) return FALLBACK_CALIBRATION;

  const results = cases.map((item) => {
    const ai = standardScore(item.ai_persona_scores);
    const human = standardScore(item.human_scores.consensus);
    return { ai, human, absoluteError: Math.abs(ai - human) };
  });

  const average = (key) => results.reduce((sum, item) => sum + item[key], 0) / results.length;
  return {
    case_count: results.length,
    ai_average: average("ai"),
    human_average: average("human"),
    mean_absolute_error: average("absoluteError")
  };
}

async function loadResearchConfig() {
  try {
    const [rubricResponse, calibrationResponse] = await Promise.all([
      fetch("config/rubric_config.json"),
      fetch("data/calibration_cases.json")
    ]);

    if (!rubricResponse.ok || !calibrationResponse.ok) throw new Error("설정 파일을 불러오지 못했습니다.");
    rubric = await rubricResponse.json();
    const calibration = summarizeCalibration(await calibrationResponse.json());
    $("calibrationSummary").textContent = `${calibration.case_count}개 사례 · AI ${calibration.ai_average.toFixed(1)}점 · 사람 합의 ${calibration.human_average.toFixed(1)}점 · 평균 오차 ${calibration.mean_absolute_error.toFixed(1)}점`;
  } catch (error) {
    rubric = DEFAULT_RUBRIC;
    const calibration = FALLBACK_CALIBRATION;
    $("calibrationSummary").textContent = `${calibration.case_count}개 사례 · AI ${calibration.ai_average.toFixed(1)}점 · 사람 합의 ${calibration.human_average.toFixed(1)}점 · 평균 오차 ${calibration.mean_absolute_error.toFixed(1)}점 · 내장 설정 사용`;
  }
}

function loadExample() {
  $("company").value = "예시제약";
  $("product").value = "데일리 밸런스 오메가3";
  $("category").value = "건강기능식품";
  $("customQuestion").value = "";
  $("content").value = "데일리 밸런스 오메가3는 생선 섭취가 적은 성인을 위한 건강기능식품입니다. 1일 1회 1캡슐을 섭취하며, 1일 섭취량 기준 EPA와 DHA 합계 900mg을 함유합니다. 개별 포장된 소프트캡슐 제품입니다. 저함량 다회 복용 제품과 비교해 1일 1회 복용 편의성을 제공합니다. 항응고제를 복용하거나 수술을 앞둔 경우 의사 또는 약사와 상담하고, 제품 라벨의 섭취 시 주의사항을 확인하세요. 제품 라벨 예시: https://example.com/official-product-label";
  $("competitor").value = "";
  $("sources").value = "";
  $("contentCount").textContent = `${$("content").value.length}자`;
  $("warning").hidden = true;
}

function resetView() {
  $("warning").hidden = true;
  $("results").hidden = true;
  $("contentCount").textContent = "0자";
}

document.addEventListener("DOMContentLoaded", () => {
  loadResearchConfig();

  $("analysisForm").addEventListener("submit", (event) => {
    event.preventDefault();
    const input = getInputValues();
    const missing = validateInput(input);

    if (missing.length) {
      $("warning").textContent = `${missing.join(", ")} 항목을 입력해 주세요.`;
      $("warning").hidden = false;
      return;
    }

    $("warning").hidden = true;
    analyzeInput(input);
  });

  $("analysisForm").addEventListener("reset", () => {
    window.setTimeout(resetView, 0);
  });

  $("loadExample").addEventListener("click", loadExample);
  $("content").addEventListener("input", (event) => {
    $("contentCount").textContent = `${event.target.value.length}자`;
  });
});
