import "./style.css";
import initiatives from "../data/initiatives.json";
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

function escapeHtml(value: string): string {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

function render(): void {
  if (!listEl) return;
  const selectedCategory = filterEl?.value ?? "all";
  const keyword = (searchEl?.value ?? "").trim().toLowerCase();

  const items = (initiatives as Initiative[]).filter((item) => {
    const matchesCategory =
      selectedCategory === "all" || item.category === selectedCategory;
    const matchesKeyword =
      keyword.length === 0 ||
      item.name.toLowerCase().includes(keyword) ||
      item.summary.toLowerCase().includes(keyword);
    return matchesCategory && matchesKeyword;
  });

  if (countEl) {
    countEl.textContent = `표시 중인 프로젝트: ${items.length}개`;
  }

  if (items.length === 0) {
    listEl.innerHTML = `<li class="empty">조건에 맞는 프로젝트가 없습니다.</li>`;
    return;
  }

  listEl.innerHTML = items
    .map(
      (item) => `
      <li class="card">
        <div class="card-header">
          <strong>${escapeHtml(item.name)}</strong>
          <span class="badge">${escapeHtml(CATEGORY_LABELS[item.category])} · ${escapeHtml(item.effort)}</span>
        </div>
        <p class="summary">${escapeHtml(item.summary)}</p>
        <a class="cta" href="${escapeHtml(item.url)}" target="_blank" rel="noopener noreferrer">참여하기 →</a>
      </li>`
    )
    .join("");
}

filterEl?.addEventListener("change", render);
searchEl?.addEventListener("input", render);
render();
