---
name: soho-course-management
description: Create or extend SOHO.LMS commercial courses, flows and tariff packages, configure installments and access periods, and diagnose automatic enrollment groups (потоковый курс, потоки, пакеты, тарифы, помесячная оплата, рассрочка, сроки обучения, автогруппы, групповой абонемент). Use for course setup and grouping, excluding lesson authoring and manual student enrollment.
---

# SOHO course management

Use [SOHO GraphQL](../soho-graphql/SKILL.md) for all LMS operations, including connection, live schema discovery, validation, consent and recovery. The field names below guide discovery. Check the authorized schema before use. For advice or a preview, describe the plan without writing.

For lesson content in an existing teaching module, use [SOHO lesson management](../soho-lesson-management/SKILL.md).

For prices, copying payment plans, monthly payments, deadlines and learning access on existing packages, go directly to [installment plans](references/installments.md).

## Choose the grouping mode before creating the course

Identify the commercial product, intended flows and packages. Resolve missing prices and dates before writing. A teaching template (AcademicDiscipline) alone has no commercial packages. Resolve the intended school and course before changing an existing one.

Set `courseCreate.input.request.courseTariffs.groupsAbsent` explicitly. The Master wizard constrains combinations that GraphQL validation alone can accept.

| Product | groupsAbsent | Expected behavior |
| --- | --- | --- |
| Ordinary course, including a scheduled course (потоковый курс) | `false` | The LMS creates a distinct enrollment group for each package in each applicable flow. Even a single package starts in this mode. |
| Group pass (групповой абонемент, `Abonnement` with `abonnement.kind = Group`) | `true` for one shared group, `false` for separate groups | Use the requested or established school choice. For multiple tariffs with no known preference, clarify before creation. The wizard defaults to shared. |
| Individual pass | `true` | Individual scheduling. Do not infer a shared student cohort. |
| Other non-pass products, including `Subscription` | `false` | Follow their own flow rules. A subscription is distinct from an abonnement. |

Never offer a shared package group for an ordinary course. If the request or a project default conflicts, explain the constraint and resolve the conflict before writing. Never create manual groups to simulate automatic ones.

## Create only what is missing

1. Set `courseTariffs.multiplicity` from the package structure (`Single` or `Multiple`), independently of `flows.kind` (`Single`, `Multiple` or `Continuous`). For example, one scheduled flow with Basic and Pro uses `flows.kind = Single` and `courseTariffs = {"multiplicity":"Multiple","groupsAbsent":false}`. Supply the required flow details from the request. Do not infer multiple flows from two packages.
2. For a new course use `courseCreate`, then read the result by ID. For an existing course or resume start with that read. Inspect product kind, `courseTariffGroupsAbsent`, flows (UID and kind), tariffs (UID and name) and their pairings. If the saved mode conflicts with the expected grouping, stop further writes and report the actual groups below. Adding packages cannot switch this flag. Do not recreate the course, move students or promise a conversion.
3. Reconcile flows and packages by ID. For `Course` with `flows.kind = Multiple`, `courseCreate` creates one scheduled flow per `flows.multiple` item plus one `Continuous` flow. Include each requested item once with `name`, `startsAt` and optional `finishesAt` (ISO 8601 with time zone). An empty list creates no scheduled flows. `Abonnement`, `Subscription` and `Webinar` use continuous flows automatically. The LMS creates a starter tariff only for `Single` package mode with a single or continuous flow. In `Multiple` package mode save each missing tariff explicitly. Reuse the intended objects, resolving ambiguous matches first.
4. To add a requested scheduled flow to an existing multiple-flow course, use `flowCreate.input.request` with course ID, name and dates. It inherits the course's flow mode and pairs with matching tariffs. It starts off sale and prices can default to free without a template. Check the resulting prices and pairings before continuing.
5. Use `courseTariffSave` with numeric `input.courseId` and the complete `patch`. Omit `input.id` for creation. Supply the existing tariff ID only for an intended update and preserve unrelated settings. Set `patch.flowBehaviour` to the target flow kind. The LMS pairs the package with **all** matching flows. Omitting a flow from `patch.courseTariffFlows` can leave a default free price. Resolve missing prices or unintended scope before writing.
6. Perform dependent writes sequentially. Stop on partial failure or unknown outcome and reconcile under the GraphQL recovery rules. No blind retries, cleanup, publication or enrollment.

## Verify the actual groups

Read `Course.courseTariffFlows` with `flowId`, `courseTariffId` and `enrollmentLearningGroup { uid }`. Compare the expected package and flow pairs with the returned rows. A course-level `entryLearningGroup` can be a shared root even when enrollment groups differ.

- For separate groups require a nonempty, distinct group UID for every expected pair. Two packages across two scheduled flows need four distinct enrollment groups for those pairs.
- For a shared group pass expect the same group UID across its tariffs within a flow. Do not apply this test to individual passes.
- Report the course, flow, package and actual group mapping. Flag missing or unexpected pairs, incompatible group IDs and incomplete reads. If verification is unavailable, state what remains unverified.
