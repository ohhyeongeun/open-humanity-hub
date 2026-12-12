import { describe, it, expect } from "vitest";
import initiatives from "../data/initiatives.json";
import { VALID_CATEGORIES, type Category } from "../src/types";

describe("initiatives dataset", () => {
  it("contains at least one initiative", () => {
    expect(initiatives.length).toBeGreaterThan(0);
  });

  it("has unique IDs, valid categories, HTTPS URLs, and meaningful summaries", () => {
    const ids = new Set<string>();

    for (const item of initiatives) {
      expect(item.id.trim().length).toBeGreaterThan(0);
      expect(ids.has(item.id)).toBe(false);
      ids.add(item.id);

      expect(item.name.trim().length).toBeGreaterThan(0);
      expect(VALID_CATEGORIES.includes(item.category as Category)).toBe(true);
      expect(item.effort.trim().length).toBeGreaterThan(0);
      expect(item.url.startsWith("https://")).toBe(true);
      expect(item.summary.trim().length).toBeGreaterThan(10);
    }
  });
});
