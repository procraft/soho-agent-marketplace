---
name: soho-crm-bonuses
description: Preview, apply and verify manual SOHO.LMS bonus credits, debits, balance targets, corrections and opening balance imports (начисление и списание бонусов). Use for individual client reward history and shared balances.
---

# SOHO CRM bonuses

Use [SOHO GraphQL](../soho-graphql/SKILL.md) for all school access, live discovery, validation, execution and recovery. Use [SOHO automation workflows](../soho-automation-workflows/SKILL.md) for future automated awards. For a list or migration read [opening balances](references/import.md) before writing. A file or preview never authorizes a change.

## Identify the balance

Resolve the intended person's Master client role and visible branch. Use the child's role when the child is the recipient, even when a parent supplied the contact. Validate the following projections against the live schema. Keep history scoped to what is needed.

```graphql
query BonusCard($id: ID!) {
  node(id: $id) {
    ... on MasterClientRole {
      uid orgId
      rewardBalances(kind: Bonus, withDeleted: true, withEmpty: true) {
        uid masterClientId balance deletedAt isNetworkShared
        reward { uid name kind }
        changeGroups(withArchived: false) {
          changes { uid reason signedAmount createdAt archivedAt comment balanceBefore balanceAfter canEdit }
        }
      }
    }
  }
}
```

Match the currency by UID and name. Use only a unique current row (`deletedAt: null`). For an existing balance use its `masterClientId` as holder. Always use the visible role's `orgId` as `forOrgId`. Explain shared network effects before writing. Check `viewer.bonusCurrencies(forOrgId:)` for UID, name, `isActive`, `isNetworkWide` and `isNetworkShared(forOrgId:)`. For a verified first assignment use the role UID and let the server resolve the holder. A missing row alone cannot establish zero. Resolve incomplete reads, inactive currencies, deleted-only history and ambiguous ownership before proceeding.

## New manual adjustment

1. Establish delta versus final target, exact amount, operation day (`YYYY-MM-DD`) and nonblank trimmed comment. Use decimal arithmetic with at most two fractional digits. Show the role, branch, currency, shared scope, before, signed change and expected after. Stop at preview for a planning request. Recheck the balance immediately before an authorized write. A changed baseline requires reconciliation. This check cannot prevent concurrent changes.
2. Follow the card's signed delta path. Use `isIncrement: true` with a positive credit or negative debit. For a target calculate target minus current. Skip zero change. For example, from 80 to 50 send -30. The API's `false` or omitted flag sets an absolute balance and can overwrite an intervening change. Never rely on overdraft behavior or silent clamping. Resolve insufficient funds or a requested negative target before writing.
3. Pass `input` with `masterClientId`, `forOrgId`, `operationDate`, `comment` and `patches: [{rewardId, amount, isIncrement: true}]`. Use variables to preserve Unicode. Authenticated context determines the author.

```graphql
mutation AdjustBonus($input: RewardBalanceManualAdjustInput!) {
  rewardBalanceManualAdjust(input: $input) {
    masterClient { uid orgId }
    grantedAchievements { achievementName spent { bonusCurrencyId amount bonusCurrency { uid name } } }
  }
}
```

4. Check `grantedAchievements` and `spent` for additional debits. Reconcile the manual change and any achievement spending separately, including other currencies. Refresh the original card. Match holder and reward, verify the expected balance and identify a **new** manual change UID against the snapshot. Compare signed amount, exact comment, operation day in the applicable time zone and available before/after fields. The day can include a server-supplied time. An older identical comment is insufficient. Report unexpected awards, discrepancies or unknown outcome and stop. Never automatically repeat or compensate.

## Correct an existing entry

Identify the exact change UID and origin first. A correction request does not imply a second credit.

- For an unarchived editable manual entry (`canEdit`), use `rewardBalanceManualChangeUpdate` with `changeUid`, `forOrgId`, positive magnitude `amount`, `isIncrement` **true for credit, false for debit**, and `comment`. Date and currency stay fixed. Verify the archived original and replacement via `changeGroups(withArchived: true)`, preserved date and resulting net balance. Deletion requires its own explicit intent.
- For an eligible learning accrual check `canCorrectAccrual` and `accrualRevision`. Use `rewardBalanceAccrualUpdate` with `changeUid`, `forOrgId`, `expectedRevision` from that read, nonnegative `amount` and `comment`. Verify revision, `accrualCorrections` and balance. Stop on revision conflict. Do not treat workflow awards as editable learning accruals.
