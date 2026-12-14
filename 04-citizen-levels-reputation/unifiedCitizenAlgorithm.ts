export const MAX_CITIZEN_TIER = 13 as const;
export const SCORE_PRECISION_SCALE = 10_000n;
export const ENGINE_CAPACITY_SCALE = 1_000_000n;
export const MIN_QUALIFYING_TX_RIAL = 1_000_000n;

export type CitizenTier =
  | 0
  | 1
  | 2
  | 3
  | 4
  | 5
  | 6
  | 7
  | 8
  | 9
  | 10
  | 11
  | 12
  | 13;

export interface CitizenTierDefinition {
  level: CitizenTier;
  title: string;
  minScore: number;
  baseCapacity: bigint;
  scaledEngineCapacity: bigint;
  psdSoulbound: true;
}

export const CITIZEN_TIERS: Record<CitizenTier, CitizenTierDefinition> = {
  0: { level: 0, title: "Guest", minScore: 0, baseCapacity: 1n, scaledEngineCapacity: 1n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  1: { level: 1, title: "Newcomer", minScore: 100, baseCapacity: 1n, scaledEngineCapacity: 1n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  2: { level: 2, title: "Journalist", minScore: 500, baseCapacity: 3n, scaledEngineCapacity: 3n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  3: { level: 3, title: "Contributor", minScore: 1_500, baseCapacity: 8n, scaledEngineCapacity: 8n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  4: { level: 4, title: "Developer", minScore: 4_000, baseCapacity: 18n, scaledEngineCapacity: 18n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  5: { level: 5, title: "Inspector", minScore: 6_000, baseCapacity: 36n, scaledEngineCapacity: 36n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  6: { level: 6, title: "Merchant", minScore: 12_000, baseCapacity: 76n, scaledEngineCapacity: 76n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  7: { level: 7, title: "Lawyer", minScore: 25_000, baseCapacity: 166n, scaledEngineCapacity: 166n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  8: { level: 8, title: "CityCouncil", minScore: 50_000, baseCapacity: 366n, scaledEngineCapacity: 366n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  9: { level: 9, title: "Mayor", minScore: 100_000, baseCapacity: 796n, scaledEngineCapacity: 796n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  10: { level: 10, title: "Governor", minScore: 200_000, baseCapacity: 1_696n, scaledEngineCapacity: 1_696n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  11: { level: 11, title: "JudgeL1", minScore: 400_000, baseCapacity: 3_696n, scaledEngineCapacity: 3_696n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  12: { level: 12, title: "JudgeL2", minScore: 800_000, baseCapacity: 7_896n, scaledEngineCapacity: 7_896n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
  13: { level: 13, title: "Dadgozar", minScore: 1_500_000, baseCapacity: 16_896n, scaledEngineCapacity: 16_896n * ENGINE_CAPACITY_SCALE, psdSoulbound: true },
};

export interface UnifiedCitizenInput {
  presenceHours: bigint;
  followersCount: bigint;
  qualifyingTransactionsCount: bigint;
  depositedRial: bigint;
  lockFollowers?: boolean;
  lockedFollowersCount?: bigint;
  currentLevel?: CitizenTier;
  preventDowngrade?: boolean;
}

export interface UnifiedCitizenOutput {
  totalScoreScaled: bigint;
  totalScore: number;
  computedLevel: CitizenTier;
  level: CitizenTier;
  tier: CitizenTierDefinition;
  canCreateProposal: boolean;
  canLeaseCapacity: boolean;
}

export function mapScoreScaledToTier(totalScoreScaled: bigint): CitizenTier {
  let tier: CitizenTier = 0;
  for (let i = 1; i <= MAX_CITIZEN_TIER; i++) {
    const candidate = i as CitizenTier;
    const thresholdScaled = BigInt(CITIZEN_TIERS[candidate].minScore) * SCORE_PRECISION_SCALE;
    if (totalScoreScaled >= thresholdScaled) {
      tier = candidate;
    } else {
      break;
    }
  }
  return tier;
}

export function runUnifiedCitizenAlgorithm(input: UnifiedCitizenInput): UnifiedCitizenOutput {
  const hours = input.presenceHours > 0n ? input.presenceHours : 0n;
  const followers =
    input.lockFollowers && input.lockedFollowersCount !== undefined
      ? (input.lockedFollowersCount > 0n ? input.lockedFollowersCount : 0n)
      : (input.followersCount > 0n ? input.followersCount : 0n);
  const txs = input.qualifyingTransactionsCount > 0n ? input.qualifyingTransactionsCount : 0n;
  const rial = input.depositedRial > 0n ? input.depositedRial : 0n;

  const totalScoreScaled =
    hours * 10_000n +
    followers * 10_000n +
    txs * 30_000n +
    rial;

  const totalScore = Number(totalScoreScaled) / Number(SCORE_PRECISION_SCALE);
  const computedLevel = mapScoreScaledToTier(totalScoreScaled);

  let level: CitizenTier = computedLevel;
  if (input.preventDowngrade && input.currentLevel !== undefined && input.currentLevel > level) {
    level = input.currentLevel;
  }

  const tier = CITIZEN_TIERS[level];

  return {
    totalScoreScaled,
    totalScore,
    computedLevel,
    level,
    tier,
    canCreateProposal: level > 0,
    canLeaseCapacity: level > 0,
  };
}
