export type FamilyMemberRole =
  | "father"
  | "mother"
  | "spouse"
  | "sister"
  | "brother"
  | "child";

export interface FamilyMemberImpactSpec {
  role: FamilyMemberRole;
  persianLabel: string;
  /** پاداش معرفی هر عضو به واحد PSD */
  psdReferralReward: number;
  /** ذخیره دیتا */
  dataStorage: number;
  /** ذخیره سرمایه انباشته */
  accumulatedCapitalStorage: number;
  /** افزایش سود پاداش معرفی PSD */
  psdReferralProfitBoost: number;
  /** میزان خشنودی */
  happiness: number;
}

export const FAMILY_LINEAGE_SPECS: Record<FamilyMemberRole, FamilyMemberImpactSpec> = {
  father: {
    role: "father",
    persianLabel: "پدر",
    psdReferralReward: 3_000_000,
    dataStorage: 7,
    accumulatedCapitalStorage: 7,
    psdReferralProfitBoost: 3,
    happiness: 0.2,
  },
  mother: {
    role: "mother",
    persianLabel: "مادر",
    psdReferralReward: 3_000_000,
    dataStorage: 7,
    accumulatedCapitalStorage: 7,
    psdReferralProfitBoost: 3,
    happiness: 0.2,
  },
  spouse: {
    role: "spouse",
    persianLabel: "همسر",
    psdReferralReward: 3_000_000,
    dataStorage: 10,
    accumulatedCapitalStorage: 10,
    psdReferralProfitBoost: 2,
    happiness: 0.2,
  },
  sister: {
    role: "sister",
    persianLabel: "خواهر",
    psdReferralReward: 2_000_000,
    dataStorage: 4,
    accumulatedCapitalStorage: 4,
    psdReferralProfitBoost: 3,
    happiness: 0.3,
  },
  brother: {
    role: "brother",
    persianLabel: "برادر",
    psdReferralReward: 2_000_000,
    dataStorage: 4,
    accumulatedCapitalStorage: 4,
    psdReferralProfitBoost: 3,
    happiness: 0.3,
  },
  child: {
    role: "child",
    persianLabel: "فرزند",
    psdReferralReward: 2_500_000,
    dataStorage: 8,
    accumulatedCapitalStorage: 10,
    psdReferralProfitBoost: 4,
    happiness: 0.2,
  },
};

export interface FamilyLineageSummary {
  totalPsdReferralReward: number;
  totalDataStorage: number;
  totalAccumulatedCapitalStorage: number;
  totalPsdReferralProfitBoost: number;
  totalHappiness: number;
}

/**
 * محاسبه مجموع اثرگذاری اعضای معرفی‌شده در دودمان خانوادگی
 */
export function calculateFamilyLineageImpact(
  introducedCounts: Partial<Record<FamilyMemberRole, number>>
): FamilyLineageSummary {
  let totalPsdReferralReward = 0;
  let totalDataStorage = 0;
  let totalAccumulatedCapitalStorage = 0;
  let totalPsdReferralProfitBoost = 0;
  let totalHappinessScaled10 = 0;

  (Object.keys(FAMILY_LINEAGE_SPECS) as FamilyMemberRole[]).forEach((role) => {
    const count = Math.max(0, introducedCounts[role] ?? 0);
    const spec = FAMILY_LINEAGE_SPECS[role];

    totalPsdReferralReward += count * spec.psdReferralReward;
    totalDataStorage += count * spec.dataStorage;
    totalAccumulatedCapitalStorage += count * spec.accumulatedCapitalStorage;
    totalPsdReferralProfitBoost += count * spec.psdReferralProfitBoost;
    totalHappinessScaled10 += Math.round(count * spec.happiness * 10);
  });

  return {
    totalPsdReferralReward,
    totalDataStorage,
    totalAccumulatedCapitalStorage,
    totalPsdReferralProfitBoost,
    totalHappiness: totalHappinessScaled10 / 10,
  };
}
