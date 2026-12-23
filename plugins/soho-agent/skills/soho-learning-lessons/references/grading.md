# Verify quiz grading settings

Follow [SOHO GraphQL](../../soho-graphql/SKILL.md) for authorization, discovery, validation and recovery. A question's scoring rule and the quiz's `isTreatScoresAsGrades` flag are independent checks. A successful MatchPairs audit says nothing about that flag. A request to verify it does not authorize changing it, which can affect existing grades.

Resolve each quiz or bank to its AcademicHomework by confirmed ID. Keep the opaque Relay ID separately from the numeric UID. Deduplicate IDs while preserving their mapping to lessons and banks. When reading homeworks for another authorized audit, include the requested flag in that same bounded selection. For known Relay IDs prefer one narrow validated query per small group, without question text or answer keys.

```graphql
query QuizGradeFlags($ids: [ID!]!) {
  nodes(ids: $ids) {
    id
    ... on AcademicHomework {
      uid kind
      detailsQuiz { isTreatScoresAsGrades }
    }
  }
}
```

Match by returned ID. Count explicit true and false separately. Null, missing, wrong-kind, duplicate or inaccessible results remain unresolved. Never infer the remaining settings from the first bank. Report coverage by bank separately from the number of questions checked.

On RATE_LIMITED stop all calls, including validation. Save the verified IDs, remaining IDs, failed call's outcome and any available request ID and retryAfter. When resuming after the indicated delay, recheck the school and grant, reconcile any uncertain call and build a new check for outstanding IDs only. Never replay a possibly executed operation automatically. If only a historical summary mentions throttling, leave the code and delay unknown.

Checks: three quiz IDs in a single bounded query can yield true, false and null. Report two checked and one unresolved. If a separate question audit already verified every pair, keep that result even if the flag check stopped.
