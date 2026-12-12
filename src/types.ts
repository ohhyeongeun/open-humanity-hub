export type Category =
  | "citizen-science"
  | "humanitarian-mapping"
  | "distributed-computing"
  | "open-knowledge"
  | "climate-health";

export interface Initiative {
  id: string;
  name: string;
  category: Category;
  effort: string;
  url: string;
  summary: string;
}

export const VALID_CATEGORIES: readonly Category[] = [
  "citizen-science",
  "humanitarian-mapping",
  "distributed-computing",
  "open-knowledge",
  "climate-health",
] as const;
