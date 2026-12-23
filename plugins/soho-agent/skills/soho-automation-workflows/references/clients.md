# Client actions

## Registration and form data

Count registrations separately from attendance. If A and B are repeats of one event and C is another event, A+B scores one and A+B+C scores two. Preserve the full OR per event, apply common restrictions and page through each set in the same scope. Deduplicate client UIDs within each event. Reconcile against the entry population. Concurrent sibling increments can lose updates. Prefer one computed total when a direct write is requested, or test a sequential design with a multi-event client before relying on it.

- For workflow steps use `SetClientFormResponse` with `clientFormResponseData` including `clientFormId`, `questionId`, supported `formula` and applicable `variantIds`. Check numeric field type and match the form, question and numeric answer together. Preserve blank versus zero.
- For an authorized direct edit `clientFormUpdateAnswers` takes the master-client role UID as `clientId`. It replaces answers in **each touched form**. Read all current answers, merge by question ID and preserve other answers, variants, files and applicable comments. Split by draft state because `isDraft` applies to the call. Stop if anything cannot round-trip or the snapshot changed. Verify every affected form including untouched answers.
- For a client tag use `AddToClientGroup` or `RemoveFromClientGroup` with `clientTagId` and explicit nonempty `recipients` such as `Student` or `Payer` as applicable. Omit legacy send flags for these actions. Enrollment uses `AddToGroup.learningGroupId` and removal uses `RemoveFromGroup.learningGroupToRemoveFromId`.

## Automated bonuses

Resolve `BonusCurrency` and recipients in this workflow's context. For a fixed credit use `kind: BonusCurrency`, `bonusCurrencyId`, positive `bonusCurrencyAmount` and `bonusCurrencyUnitPercent: false`. For count-based rewards use exclusive branches per supported count, amount = count × rate. Chain a form receipt to confirmed success. If the receipt fails after credit, repair only the receipt within scope.

For a debit once per person, use a client workflow with an explicit re-entry rule. Two eligible orders must not cause two debits. Compare the unique clients of any related order campaign with the intended debit segment. Check shared holders. Test the balance of the same currency used by the action.

| Desired debit | Balance B and positive cap L | Amount | Percent |
| --- | --- | --- | --- |
| Up to L | 0 < B ≤ L | -100 | true |
| Up to L | B > L | -L | false |
| Entire positive balance | B > 0 | -100 | true |

Evaluate the branches before any debit can change eligibility. Check missing, zero, just below, equal to and just above L. Percentage uses the current holder balance rounded to hundredths for the resulting amount. A failure child with `prevResStatus: "false"` changes insufficient-funds handling. Check this before modifying branches. A marker tag proves only its own step. Reconcile log result, error and each recipient's actual ledger before recovery. Never replay a debit based only on a missing tag or form response.
