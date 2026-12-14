# Citizen Levels & Reputation System

A unified citizen reputation algorithm designed for the Rang Metaverse ecosystem. This module evaluates citizen activity, calculates reputation scores, assigns citizen tiers, and determines the corresponding base capacity and eligibility flags.

The repository section also documents the broader smart contract ecosystem, which contains an independent Level & Access system. These two systems operate alongside each other but have separate responsibilities and progression logic.

---

## Table of Contents

- [Overview](#overview)
- [System Architecture](#system-architecture)
- [Citizen Reputation Engine](#citizen-reputation-engine)
- [Scoring Model](#scoring-model)
- [Citizen Tiers](#citizen-tiers)
- [Capacity Model](#capacity-model)
- [Input and Output Interfaces](#input-and-output-interfaces)
- [Algorithm Workflow](#algorithm-workflow)
- [Usage Example](#usage-example)
- [Independent Level & Access System](#independent-level--access-system)
- [Smart Contract Ecosystem](#smart-contract-ecosystem)
- [Implementation Notes](#implementation-notes)
- [Technology Stack](#technology-stack)
- [License](#license)

---

## Overview

The Citizen Levels & Reputation System is designed to evaluate citizen participation and activity within the Rang Metaverse.

The reputation engine calculates a numerical score using four primary factors:

1. Presence hours
2. Followers count
3. Qualifying transaction count
4. Deposited Rial

Based on the resulting score, each citizen is assigned one of 14 reputation statuses, ranging from Level 0 (Guest) to Level 13 (Dadgozar).

Each reputation tier defines:

- Minimum required reputation score
- Base capacity
- Scaled engine capacity
- PSD Soulbound configuration

The system also calculates eligibility flags for proposal creation and capacity leasing.

### Main Objectives

- Quantify citizen participation.
- Establish a consistent reputation scoring model.
- Assign reputation tiers based on predefined thresholds.
- Define capacity parameters for each citizen tier.
- Support optional follower-count locking.
- Support optional downgrade prevention.
- Provide structured outputs for integration with other application components.

---

## System Architecture

The architecture consists of two independent systems.

### 1. Citizen Reputation System

The reputation system evaluates citizen activity and determines reputation status.

Its responsibilities include:

- Activity-based score calculation.
- Citizen reputation classification.
- Capacity configuration.
- Reputation-based eligibility flags.

### 2. Level & Access System

The Level & Access system is a separate smart contract-based progression and access-control architecture.

Its responsibilities include:

- 13-level progression.
- 7-step XP-based progression structure.
- Soulbound access keys.
- NFT reward management.
- ERC-1155 digital assets.
- Whitelist and registration management.
- Wallet-based access control.

### Relationship Between the Two Systems

These systems are complementary but independent.

| Component | Citizen Reputation | Level & Access |
|---|---|---|
| Primary purpose | Reputation evaluation | Progression and access |
| Main mechanism | Activity-based scoring | XP and level rules |
| Level structure | Guest to Dadgozar (0–13) | 13 levels and 7 steps |
| Capacity configuration | Yes | Not defined by the reputation algorithm |
| Soulbound assets | PSD configuration flag | Soulbound NFT access keys |
| Smart contract responsibilities | Not implemented by the TypeScript algorithm itself | Managed by Solidity contracts |

The existence of both systems does not imply that their level values are interchangeable or that they are automatically synchronized. Any integration between them must be implemented and verified separately.

---

## Citizen Reputation Engine

The main implementation is provided in:

`unifiedCitizenAlgorithm.ts`

The engine exposes the following core definitions and functions:

| Name | Description |
|---|---|
| `CITIZEN_TIERS` | Defines all citizen reputation tiers |
| `CitizenTier` | Type definition for levels 0 through 13 |
| `CitizenTierDefinition` | Structure describing each tier |
| `UnifiedCitizenInput` | Input parameters for reputation calculation |
| `UnifiedCitizenOutput` | Result structure |
| `mapScoreScaledToTier()` | Maps a scaled score to a reputation tier |
| `runUnifiedCitizenAlgorithm()` | Executes the complete reputation calculation |

### Core Constants

```typescript
export const MAX_CITIZEN_TIER = 13 as const;
export const SCORE_PRECISION_SCALE = 10_000n;
export const ENGINE_CAPACITY_SCALE = 1_000_000n;
export const MIN_QUALIFYING_TX_RIAL = 1_000_000n;
```

| Constant | Value | Purpose |
|---|---:|---|
| `MAX_CITIZEN_TIER` | 13 | Highest reputation level |
| `SCORE_PRECISION_SCALE` | 10,000 | Score precision factor |
| `ENGINE_CAPACITY_SCALE` | 1,000,000 | Capacity scaling factor |
| `MIN_QUALIFYING_TX_RIAL` | 1,000,000 | Minimum qualifying transaction amount defined by the algorithm module |

---

## Scoring Model

The reputation score is calculated using four variables.

| Variable | Description | Coefficient |
|---|---|---:|
| `a` | Citizen presence hours | 1 |
| `b` | Followers count | 1 |
| `c` | Qualifying transaction count | 3 |
| `d` | Deposited Rial | 0.0001 |

### Mathematical Formula

The resulting reputation score is:

\[
Score = a + b + (3 \times c) + \frac{d}{10,000}
\]

Where:

- `a` = Presence hours
- `b` = Followers count
- `c` = Qualifying transaction count
- `d` = Deposited amount in Rial

### Internal Precision

The implementation uses BigInt arithmetic to preserve precision during score calculation.

```typescript
const totalScoreScaled =
  hours * 10_000n +
  followers * 10_000n +
  txs * 30_000n +
  rial;
```

The human-readable score is calculated as:

```typescript
const totalScore =
  Number(totalScoreScaled) / Number(SCORE_PRECISION_SCALE);
```

Using a scaled integer representation helps avoid floating-point arithmetic during the core calculation.

### Qualifying Transactions

The transaction-count input represents qualifying transactions, not necessarily every transaction performed by a citizen.

According to the scoring model, qualifying buy/sell transactions must exceed 1,000,000 Rial and generate commission.

The upstream data-processing component must identify and count qualifying transactions before passing the count to the reputation engine.

---

## Citizen Tiers

The reputation engine defines 14 statuses, from Level 0 to Level 13.

| Level | Citizen Title | Minimum Score | Base Capacity |
|---:|---|---:|---:|
| 0 | Guest | 0 | 1 |
| 1 | Newcomer | 100 | 1 |
| 2 | Journalist | 500 | 3 |
| 3 | Contributor | 1,500 | 8 |
| 4 | Developer | 4,000 | 18 |
| 5 | Inspector | 6,000 | 36 |
| 6 | Merchant | 12,000 | 76 |
| 7 | Lawyer | 25,000 | 166 |
| 8 | CityCouncil | 50,000 | 366 |
| 9 | Mayor | 100,000 | 796 |
| 10 | Governor | 200,000 | 1,696 |
| 11 | JudgeL1 | 400,000 | 3,696 |
| 12 | JudgeL2 | 800,000 | 7,896 |
| 13 | Dadgozar | 1,500,000 | 16,896 |

### Tier Assignment

The `mapScoreScaledToTier()` function checks the citizen's scaled score against the minimum threshold of each tier.

The highest tier whose threshold is satisfied becomes the computed reputation level.

```typescript
const computedLevel =
  mapScoreScaledToTier(totalScoreScaled);
```

A citizen who does not meet the minimum score for Level 1 remains at Level 0 (Guest).

---

## Capacity Model

Each citizen tier contains two capacity values:

- `baseCapacity`
- `scaledEngineCapacity`

The scaled capacity is calculated using:

\[
ScaledCapacity = BaseCapacity \times 1,000,000
\]

For example, Level 5 (Inspector) has:

```typescript
{
  level: 5,
  title: "Inspector",
  minScore: 6000,
  baseCapacity: 36n,
  scaledEngineCapacity: 36n * ENGINE_CAPACITY_SCALE,
  psdSoulbound: true
}
```

The algorithm returns capacity configuration as part of the selected tier.

It does not independently execute a capacity lease or allocate resources. Actual leasing operations must be handled by the relevant application or smart contract components.

---

## Input and Output Interfaces

### UnifiedCitizenInput

The algorithm accepts the following input structure:

```typescript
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
```

| Parameter | Type | Description |
|---|---|---|
| `presenceHours` | `bigint` | Citizen presence hours |
| `followersCount` | `bigint` | Current follower count |
| `qualifyingTransactionsCount` | `bigint` | Number of qualifying transactions |
| `depositedRial` | `bigint` | Deposited amount in Rial |
| `lockFollowers` | `boolean` | Enables the locked follower-count input |
| `lockedFollowersCount` | `bigint` | Previously locked follower count |
| `currentLevel` | `CitizenTier` | Existing reputation level |
| `preventDowngrade` | `boolean` | Prevents the returned level from falling below the supplied current level |

All numeric inputs used by the algorithm are represented as BigInt.

### UnifiedCitizenOutput

The algorithm returns:

```typescript
export interface UnifiedCitizenOutput {
  totalScoreScaled: bigint;
  totalScore: number;
  computedLevel: CitizenTier;
  level: CitizenTier;
  tier: CitizenTierDefinition;
  canCreateProposal: boolean;
  canLeaseCapacity: boolean;
}
```

| Output | Description |
|---|---|
| `totalScoreScaled` | Exact scaled score represented as BigInt |
| `totalScore` | Human-readable score |
| `computedLevel` | Level calculated directly from the score |
| `level` | Final level after optional downgrade prevention |
| `tier` | Complete configuration of the selected tier |
| `canCreateProposal` | Proposal eligibility flag |
| `canLeaseCapacity` | Capacity leasing eligibility flag |

Both eligibility flags are true when the final reputation level is greater than zero.

---

## Algorithm Workflow

The reputation calculation follows this sequence:

1. Receive citizen activity data.
2. Normalize negative input values to zero.
3. Select either the current follower count or locked follower count.
4. Calculate the scaled reputation score.
5. Convert the scaled score into its human-readable representation.
6. Determine the computed reputation tier.
7. Apply optional downgrade prevention.
8. Retrieve the selected tier configuration.
9. Calculate eligibility flags.
10. Return the complete reputation result.

### Workflow Diagram

```text
Citizen Activity Data
        |
        v
Input Normalization
        |
        v
Follower Count Selection
        |
        v
Scaled Score Calculation
        |
        v
Reputation Tier Mapping
        |
        v
Optional Downgrade Prevention
        |
        v
Tier & Capacity Configuration
        |
        v
Eligibility Flags
        |
        v
Unified Citizen Output
```

---

## Usage Example

### Import the Algorithm

```typescript
import {
  runUnifiedCitizenAlgorithm
} from "./unifiedCitizenAlgorithm";
```

### Execute a Reputation Calculation

```typescript
const result = runUnifiedCitizenAlgorithm({
  presenceHours: 10n,
  followersCount: 1000n,
  qualifyingTransactionsCount: 10n,
  depositedRial: 50_000_000n
});

console.log(result);
```

### Expected Calculation

Input values:

| Variable | Value |
|---|---:|
| Presence hours | 10 |
| Followers | 1,000 |
| Qualifying transactions | 10 |
| Deposited Rial | 50,000,000 |

Calculation:

\[
Score = 10 + 1000 + (10 \times 3) + 5000
\]

\[
Score = 6040
\]

The resulting reputation status is:

| Property | Result |
|---|---|
| Total Score | 6,040 |
| Computed Level | 5 |
| Citizen Title | Inspector |
| Base Capacity | 36 |
| Scaled Engine Capacity | 36,000,000 |
| Can Create Proposal | true |
| Can Lease Capacity | true |

---

## Independent Level & Access System

Alongside the Citizen Reputation Engine, the Rang Metaverse ecosystem contains a separate Solidity-based Level & Access system.

This system is responsible for user progression, access rights, NFT-based keys, rewards, and registration workflows.

It follows its own 13-level and 7-step XP-based progression architecture.

### Main Responsibilities

- XP-based progression.
- Level advancement and access rules.
- Soulbound access-key NFTs.
- NFT reward distribution.
- ERC-1155 assets and items.
- Whitelist verification.
- User registration and wallet assignment.
- Contract-based access control.

### Important Distinction

The Level & Access system is not the implementation of the Citizen Reputation scoring algorithm.

The reputation algorithm calculates a citizen's status from activity-based inputs, while the independent progression system manages XP-based levels and access rules.

The two systems may be connected through an integration layer, but their internal logic and state should remain clearly separated.

---

## Smart Contract Ecosystem

The Solidity smart contract suite has been developed as a separate part of the Rang Metaverse ecosystem.

The following contracts are documented in the main project architecture:

| Contract | Responsibility |
|---|---|
| `LevelRewardNFT.sol` | Level-based reward NFTs |
| `LevelKeyNFT.sol` | Soulbound access keys |
| `LevelAssets1155.sol` | ERC-1155 assets, items, and rewards |
| `MerkleWhitelist.sol` | Merkle-based whitelist verification |
| `BatchUserStorage.sol` | Bulk user registration and internal wallet balances |
| `ProductionLevelSystem.sol` | XP-based progression across 13 levels and 7 steps |
| `ThirteenLevelAccess.sol` | Access control, key purchases, and level rules |
| `WhitelistWithLevels.sol` | Initial registration, user IDs, and custom codes |
| `ThirteenLevelAccessWithWhitelist.sol` | Whitelist integration with NFT reward and key minting |
| `WhitelistWithLevelsAdvanced.sol` | Dynamic wallet assignment to user IDs |
| `UserStorage.sol` | User information, multi-token balances, and digital asset storage |
| `ThirteenLevelAccessKey_Deployable.sol` | Optimized deployable access-key implementation |
| `PSCSystem.t.sol` | Foundry unit and scenario tests |

### Smart Contract Technology

The documented contract architecture uses:

- Solidity `0.8.24`
- OpenZeppelin Contracts v5
- Foundry
- ERC-721
- ERC-1155
- Merkle whitelist verification
- Ownable2Step
- Reentrancy protection
- Custom errors

The exact responsibilities and interactions of individual contracts should be verified against their Solidity implementations.

The smart contract suite is documented here as a separate Level & Access subsystem; it should not be interpreted as proof that the TypeScript reputation engine is already deployed on-chain or directly connected to every listed contract.

---

## Implementation Notes

The following implementation details are important for developers integrating this module.

### 1. Input Validation

The algorithm normalizes negative values to zero.

However, it does not independently validate the origin or authenticity of the input data.

Presence hours, follower counts, deposited amounts, and qualifying transaction counts should be validated by the upstream data-processing layer.

### 2. Qualifying Transaction Filtering

`MIN_QUALIFYING_TX_RIAL` is declared as a constant in the source code.

The current `runUnifiedCitizenAlgorithm()` implementation does not enforce this minimum transaction amount internally.

The upstream transaction-processing component must filter qualifying transactions before passing their count to the algorithm.

### 3. Follower Locking

When `lockFollowers` is enabled and `lockedFollowersCount` is supplied, the algorithm uses the locked count instead of the current follower count.

This is an input-selection mechanism. It does not independently store or persist a locked follower balance.

### 4. Downgrade Prevention

When `preventDowngrade` is enabled and a valid `currentLevel` is provided, the returned level cannot be lower than that current level.

The output includes both:

- `computedLevel`: The score-based level.
- `level`: The final level after applying downgrade prevention.

This behavior does not persist the level between executions. Persistence must be implemented by the application or another state-management component.

### 5. BigInt Precision

The algorithm uses BigInt for its main score and capacity calculations.

`totalScoreScaled` preserves the exact integer result.

However, `totalScore` is converted to a JavaScript Number for readability. Very large values may exceed JavaScript's safe integer precision when converted this way.

For precision-sensitive operations, use `totalScoreScaled`.

### 6. Capacity Leasing

The algorithm returns the capacity configuration of the selected tier.

It does not perform an actual capacity lease, transfer, reservation, or resource allocation.

Those operations belong to the relevant execution layer.

### 7. PSD Soulbound Configuration

Each reputation tier defines:

```typescript
psdSoulbound: true
```

This is a tier configuration property. The TypeScript algorithm itself does not mint, transfer, or enforce Soulbound tokens.

Actual token behavior must be implemented and enforced by the relevant smart contract.

---

## Technology Stack

| Technology | Purpose |
|---|---|
| TypeScript | Reputation algorithm implementation |
| BigInt | High-precision integer calculations |
| Solidity | Independent smart contract ecosystem |
| OpenZeppelin v5 | Smart contract libraries |
| ERC-721 | NFT access keys and rewards |
| ERC-1155 | Multi-token assets |
| Foundry | Smart contract testing |
| GitHub | Source code and technical documentation |

---

## License

This project is distributed under the MIT License, as specified by the main smart contract project documentation.

---

## Project Summary

The Citizen Levels & Reputation module provides an activity-based reputation calculation engine for the Rang Metaverse ecosystem.

It transforms citizen activity data into a structured reputation score, maps that score to one of 14 citizen statuses, and returns tier-specific capacity configuration and eligibility flags.

The ecosystem also includes an independent Solidity-based Level & Access system responsible for XP progression, NFT access keys, rewards, whitelist management, and smart contract access control.

Together, these systems provide complementary components for citizen reputation, digital progression, and access management within the Rang Metaverse architecture.
