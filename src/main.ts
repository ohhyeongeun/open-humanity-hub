import "./style.css";
import initiatives from "../data/initiatives.json";
import { filterInitiatives, isSafeHttpsUrl } from "./initiatives";
import type { Category, Initiative } from "./types";

const CATEGORY_LABELS: Record<Category, string> = {
  "humanitarian-mapping": "인도주의 지도",
  "citizen-science": "시민 과학",
  "distributed-computing": "분산 컴퓨팅",
  "open-knowledge": "오픈 지식",
  "climate-health": "기후·보건",
};

const listEl = document.querySelector<HTMLUListElement>("#initiative-list");
const filterEl = document.querySelector<HTMLSelectElement>("#category-filter");
const searchEl = document.querySelector<HTMLInputElement>("#search-input");
const countEl = document.querySelector<HTMLParagraphElement>("#result-count");

function createCard(item: Initiative): HTMLLIElement {
  const card = document.createElement("li");
  card.className = "card";

  const header = document.createElement("div");
  header.className = "card-header";

  const title = document.createElement("strong");
  title.textContent = item.name;
  header.append(title);

  const badge = document.createElement("span");
  badge.className = "badge";
  badge.textContent = `${CATEGORY_LABELS[item.category]} · ${item.effort}`;
  header.append(badge);

  const summary = document.createElement("p");
  summary.className = "summary";
  summary.textContent = item.summary;

  card.append(header, summary);

  if (isSafeHttpsUrl(item.url)) {
    const link = document.createElement("a");
    link.className = "cta";
    link.href = item.url;
    link.target = "_blank";
    link.rel = "noopener noreferrer";
    link.textContent = "참여하기 →";
    card.append(link);
  }

  return card;
}

function render(): void {
  if (!listEl) return;
  const selectedCategory = filterEl?.value ?? "all";
  const keyword = searchEl?.value ?? "";

  const items = filterInitiatives(
    initiatives as Initiative[],
    selectedCategory,
    keyword
  );

  if (countEl) {
    countEl.textContent = `표시 중인 프로젝트: ${items.length}개`;
  }

  if (items.length === 0) {
    const empty = document.createElement("li");
    empty.className = "empty";
    empty.textContent = "조건에 맞는 프로젝트가 없습니다.";
    listEl.replaceChildren(empty);
    return;
  }

  listEl.replaceChildren(...items.map(createCard));
}

filterEl?.addEventListener("change", render);
searchEl?.addEventListener("input", render);
render();
