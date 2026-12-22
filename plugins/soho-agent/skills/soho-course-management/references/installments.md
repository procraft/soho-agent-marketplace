# Installment plans for existing packages

Use [SOHO GraphQL](../../soho-graphql/SKILL.md) for every operation and [batch execution](../../soho-graphql/references/batches.md) across tariffs. Check each named document separately against the live schema. Never infer missing fields from a failed request.

## Resolve the intended rows

Resolve the opaque Course node ID and numeric flow and tariff IDs in the requested school. Include source and destination when copying. Inspect the tariff's complete current settings across all matching flows before building a replacement patch.

```graphql
query PlanRows($course: ID!, $flows: [Int!]) {
  viewer { org { uid timezoneName } }
  node(id: $course) {
    ... on Course {
      courseTariffFlows(flowIds: $flows) { id courseTariffId flowId }
    }
  }
}
```

Match the exact pair, then use its opaque row id below. Starting at CourseTariffFlow avoids multiplying every nested payment field by another list. Verify returned identity. Older servers may expose an id that the node resolver cannot decode. If direct lookup is known to be unavailable, use narrow courseTariffFlows projections with the exact flow and tariff identity. Null, errors and unknown outcomes require investigation. Never treat them as an empty plan.

```graphql
query PlanRow($row: ID!) {
  node(id: $row) {
    ... on CourseTariffFlow {
      courseTariffId flowId
      priceDetails {
        kind fixed { priceReal priceMarketing }
        partialPayment {
          kind studentPaymentStatus
          complex {
            defaultUid
            items {
              uid name triggerKind amountKind availability extraCharge { amount unit }
              payments {
                name amountInPercentages denyPayDaysBefore
                deadline { triggerAction triggerOrder exact timeUnit { amount unit } }
                visibility { kind absolute { from to } }
                learningPeriod { startedAt finishedAt }
              }
            }
          }
        }
      }
    }
  }
}
```

This projection covers percentage payments with absolute periods. Expand for the actual variants, including relative offsets, fixed amounts, fees, descriptions and non-payment settings needed for saving. If validation rejects a wide selection, read deadline, visibility and learning period separately using the same row and scheme IDs. Individual payments have no UID. Correlate by unchanged order and matching labels within the same scheme UID. Stop if the plan changed or matching is ambiguous. Never retry an unknown execution automatically.

## Build the change

- Map the requested source scheme to the destination. Preserve destination identities, other schemes, default selection and unrelated flows unless the request changes them. Resolve conflicts with existing payments or sales conditions before overwriting. Never assume a source scheme ID is valid for a new destination.
- Determine the real price, surcharge, amount mode, count, rounding and any distinct initial payment. For plain equal shares with no fees each is 100 / count percent. Reconcile percentages, currency precision and total. Do not silently move a remainder or substitute the marketing price.
- Calculate monthly dates as local calendar dates in the requested zone. For school time use the target school's IANA timezoneName for each date. Legacy timezoneOffset and orgTimezoneOffset are deprecated and can disagree with it. Do not apply the operator's offset or reuse today's offset. Resolve missing zones, skipped or repeated local times and short-month rules where material. Serialize explicit offsets. Compare both the instant and local calendar boundary on read-back.
- Keep deadlines distinct from visibility and learning access. The editor omits the first deadline. ManuallyByChoice clears deadlines. Automatically needs subsequent deadlines. For an eligible subsequent exact date use triggerAction ExactDate, triggerOrder AfterTriggerAction, timeUnit {amount: 0, unit: Days}, exact at local midnight for date-only input and orderAfterExact null. Use denyPayDaysBefore only for Manually. If the requested first date means payment availability, set the applicable visibility start. Clarify ambiguous intent.
- Preserve relative periods when requested. For enabled absolute date-only visibility and learning periods use local start of day and inclusive end of day (23:59:59.999). Keep explicit times when supplied. Check each start, end, ordering and intended access between payments. Do not infer learning access from payment visibility.

## Save and verify

Build CourseTariffSaveInput from the current editable state. Supply numeric courseId, existing tariff id and complete patch including courseTariffFlows. Convert output variants to their live input types. Preserve unedited checkout, pricing, access and group settings. If required state cannot be read, do not replace it. Refresh before saving, use revision checks where available and resolve concurrent differences. Save once per changed tariff.

```graphql
mutation SavePlan($input: CourseTariffSaveInput!) {
  courseTariffSave(input: $input) { courseTariff { uid name } }
}
```

Confirm the exact returned tariff UID. Re-read the affected rows and compare price, scheme, number and order of payments, amounts and totals, triggers, deadlines, both visibility bounds and both learning bounds. Check preserved flows and settings. Report missing or differing fields per package. A visibility kind alone cannot verify dates.

## Synthetic checks

- A 900 package split into three equal monthly payments without fees totals 300 × 3. Check each month, including the first visibility start and the two subsequent automatic deadlines.
- A valid manually selectable plan has no deadlines. Preserve that mode and its independent learning periods when updating prices.
- A destination has another scheme and an unrelated flow. Preserve both. If the source end date cannot be recovered, defer copying. If a successful save is followed by only the visibility kind, report incomplete verification.
