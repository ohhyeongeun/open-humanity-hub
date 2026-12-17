import { describe, expect, it } from "vitest";
import initiatives from "../data/initiatives.json";
import {
  filterInitiatives,
  isSafeHttpsUrl,
  validateInitiatives,
} from "../src/initiatives";
import { VALID_CATEGORIES, type Category, type Initiative } from "../src/types";

const DATASET = initiatives as Initiative[];

describe("isSafeHttpsUrl", () => {
  it("accepts valid https URLs", () => {
    expect(isSafeHttpsUrl("https://tasks.hotosm.org/")).toBe(true);
    expect(isSafeHttpsUrl("https://example.org/path?q=1#top")).toBe(true);
  });

  it("rejects non-https, malformed, or dangerous URLs", () => {
    expect(isSafeHttpsUrl("http://example.org/")).toBe(false);
    expect(isSafeHttpsUrl("javascript:alert(1)")).toBe(false);
    expect(isSafeHttpsUrl("data:text/html,<script>alert(1)</script>")).toBe(
      false
    );
    expect(isSafeHttpsUrl("https://")).toBe(false);
    expect(isSafeHttpsUrl("not-a-url")).toBe(false);
    expect(isSafeHttpsUrl("")).toBe(false);
  });
});

describe("filterInitiatives", () => {
  it("returns all items when category is all and keyword is empty", () => {
    expect(filterInitiatives(DATASET, "all", "")).toHaveLength(DATASET.length);
    expect(filterInitiatives(DATASET, "all", "   ")).toHaveLength(
      DATASET.length
    );
  });

  it("filters by category", () => {
    const filtered = filterInitiatives(DATASET, "distributed-computing", "");
    expect(filtered.length).toBeGreaterThan(0);
    expect(
      filtered.every((item) => item.category === "distributed-computing")
    ).toBe(true);
  });

  it("matches keyword case-insensitively across name and summary", () => {
    const byName = filterInitiatives(DATASET, "all", "zooniverse");
    expect(byName.map((item) => item.id)).toEqual(["zooniverse"]);

    const bySummary = filterInitiatives(DATASET, "all", "위성 지도");
    expect(bySummary.map((item) => item.id)).toEqual(["hot-osm"]);
  });

  it("combines category and keyword filters", () => {
    expect(filterInitiatives(DATASET, "open-knowledge", "zooniverse")).toEqual(
      []
    );
    expect(
      filterInitiatives(DATASET, "open-knowledge", "wikipedia").map(
        (item) => item.id
      )
    ).toEqual(["wikipedia"]);
  });
});

describe("validateInitiatives and dataset schema", () => {
  it("passes full validation for data/initiatives.json", () => {
    expect(validateInitiatives(DATASET)).toEqual([]);
  });

  it("enforces CONTRIBUTING.md id format, URL parsing, unique IDs, and unique URLs", () => {
    const ids = new Set<string>();
    const urls = new Set<string>();

    expect(DATASET.length).toBeGreaterThan(0);
    for (const item of DATASET) {
      expect(item.id).toMatch(/^[a-z0-9-]+$/);
      expect(ids.has(item.id)).toBe(false);
      ids.add(item.id);

      expect(item.name.trim().length).toBeGreaterThan(0);
      expect(VALID_CATEGORIES.includes(item.category as Category)).toBe(true);
      expect(item.effort.trim().length).toBeGreaterThan(0);

      const parsed = new URL(item.url);
      expect(parsed.protocol).toBe("https:");
      expect(urls.has(parsed.href)).toBe(false);
      urls.add(parsed.href);

      expect(item.summary.trim().length).toBeGreaterThan(10);
    }
  });

  it("reports schema errors for malformed or duplicate entries", () => {
    const badEntries: Initiative[] = [
      {
        id: "Invalid_ID",
        name: "",
        category: "citizen-science",
        effort: "",
        url: "http://insecure.example.org/",
        summary: "short",
      },
      {
        id: "dup-id",
        name: "One",
        category: "open-knowledge",
        effort: "5 min",
        url: "https://example.org/same",
        summary: "충분히 긴 정상적인 설명입니다.",
      },
      {
        id: "dup-id",
        name: "Two",
        category: "open-knowledge",
        effort: "5 min",
        url: "https://example.org/same",
        summary: "충분히 긴 정상적인 설명입니다.",
      },
    ];

    const errors = validateInitiatives(badEntries);
    expect(errors.some((e) => e.includes("invalid id"))).toBe(true);
    expect(errors.some((e) => e.includes("duplicate id"))).toBe(true);
    expect(errors.some((e) => e.includes("duplicate url"))).toBe(true);
    expect(errors.some((e) => e.includes("valid https:// URL"))).toBe(true);
    expect(validateInitiatives([])).toHaveLength(1);
  });
});
