export type BuildingUsageType = "residential" | "commercial" | "educational";

export interface BuildingConstructionInput {
  /** عرض بنا (متر) */
  widthMeters: number;
  /** طول بنا (متر) */
  lengthMeters: number;
  /** نوع کاربری بنا */
  usage: BuildingUsageType;
  /** ضریب گام تراکم (در الگوریتم مرجع: 1، 2 یا 3 که در ضریب 0.1 ضرب می‌شود) */
  densityStep: number;
  /** شاخص خشنودی لانچ‌شده */
  launchedHappiness: number;
}

export interface BuildingConstructionResult {
  areaSquareMeters: number;
  usageFactor: number;
  densityFactor: number;
  /** مقدار موردنیاز برای شروع ساخت بر اساس فرمول مرجع */
  requiredSatisfactionToStart: number;
  /** ساعت تکمیل سازه */
  completionHours: number;
  /** روز تکمیل سازه (ساعت ÷ 24) */
  completionDays: number;
}

export const BUILDING_USAGE_FACTORS: Record<BuildingUsageType, number> = {
  residential: 0.1, // مسکونی
  commercial: 0.2,  // تجاری
  educational: 0.3, // آموزشی
};

export const BUILDING_CONSTANTS = {
  DENSITY_UNIT_FACTOR: 0.1,
  REQUIRED_HAPPINESS_DIVISOR: 100,
  COMPLETION_HOURS_MULTIPLIER: 288_000,
  HOURS_PER_DAY: 24,
} as const;

/**
 * محاسبه رضایت/مقدار موردنیاز شروع ساخت و زمان تکمیل سازه (ساعت و روز)
 */
export function calculateBuildingConstruction(
  input: BuildingConstructionInput
): BuildingConstructionResult {
  if (input.widthMeters <= 0 || input.lengthMeters <= 0) {
    throw new Error("Building width and length must be greater than zero.");
  }
  if (input.densityStep <= 0) {
    throw new Error("Density step must be greater than zero.");
  }
  if (input.launchedHappiness <= 0) {
    throw new Error("Launched happiness must be greater than zero.");
  }

  const areaSquareMeters = input.widthMeters * input.lengthMeters;
  const usageFactor = BUILDING_USAGE_FACTORS[input.usage];
  const densityFactor = Number((input.densityStep * BUILDING_CONSTANTS.DENSITY_UNIT_FACTOR).toFixed(4));

  const requiredSatisfactionToStart =
    (areaSquareMeters * usageFactor * densityFactor) /
    BUILDING_CONSTANTS.REQUIRED_HAPPINESS_DIVISOR;

  const completionHours =
    (requiredSatisfactionToStart * BUILDING_CONSTANTS.COMPLETION_HOURS_MULTIPLIER) /
    input.launchedHappiness;

  const completionDays = completionHours / BUILDING_CONSTANTS.HOURS_PER_DAY;

  return {
    areaSquareMeters,
    usageFactor,
    densityFactor,
    requiredSatisfactionToStart,
    completionHours,
    completionDays,
  };
}
