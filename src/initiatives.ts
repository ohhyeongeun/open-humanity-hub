import { VALID_CATEGORIES, type Category, type Initiative } from "./types";

const ID_PATTERN = /^[a-z0-9-]+$/;

export function isSafeHttpsUrl(value: string): boolean {
  try {
    const parsed = new URL(value);
    return parsed.protocol === "https:" && parsed.hostname.length > 0;
  } catch {
    return false;
  }
}

export function filterInitiatives(
  items: readonly Initiative[],
  selectedCategory: string,
  rawKeyword: string
): Initiative[] {
  const keyword = rawKeyword.trim().toLowerCase();
  return items.filter((item) => {
    const matchesCategory =
      selectedCategory === "all" || item.category === selectedCategory;
    const matchesKeyword =
      keyword.length === 0 ||
      item.name.toLowerCase().includes(keyword) ||
      item.summary.toLowerCase().includes(keyword);
    return matchesCategory && matchesKeyword;
  });
}

export function validateInitiatives(items: readonly Initiative[]): string[] {
  const errors: string[] = [];
  if (items.length === 0) {
    errors.push("Dataset must contain at least one initiative.");
    return errors;
  }

  const seenIds = new Set<string>();
  const seenUrls = new Set<string>();

  for (const [index, item] of items.entries()) {
    const prefix = `initiatives[${index}]`;
    if (!ID_PATTERN.test(item.id)) {
      errors.push(`${prefix}: invalid id "${item.id}" (must match ^[a-z0-9-]+$).`);
    } else if (seenIds.has(item.id)) {
      errors.push(`${prefix}: duplicate id "${item.id}".`);
    } else {
      seenIds.add(item.id);
    }

    if (item.name.trim().length === 0) {
      errors.push(`${prefix}: name must not be empty.`);
    }

    if (!VALID_CATEGORIES.includes(item.category as Category)) {
      errors.push(`${prefix}: invalid category "${String(item.category)}".`);
    }

    if (item.effort.trim().length === 0) {
      errors.push(`${prefix}: effort must not be empty.`);
    }

    if (!isSafeHttpsUrl(item.url)) {
      errors.push(`${prefix}: url "${item.url}" must be a valid https:// URL.`);
    } else {
      const normalizedUrl = new URL(item.url).href;
      if (seenUrls.has(normalizedUrl)) {
        errors.push(`${prefix}: duplicate url "${item.url}".`);
      } else {
        seenUrls.add(normalizedUrl);
      }
    }

    if (item.summary.trim().length <= 10) {
      errors.push(`${prefix}: summary must be longer than 10 characters.`);
    }
  }

  return errors;
}
