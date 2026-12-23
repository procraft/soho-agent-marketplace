# Opening balances

Follow [batch execution](../../soho-graphql/references/batches.md) and [manual adjustment](../SKILL.md). Work from prepared rows with confirmed column meanings. Preserve the originals.

1. Keep source keys as strings including leading zeros. For a child balance use the verified mapping from that child's row key to the child's SOHO client ID. Never substitute the supervisor's ID. For missing client records use [client import](../../soho-crm-client-import/SKILL.md) only within the requested scope.
2. Separate unmatched, duplicate, ambiguous, invalid, negative and overprecision rows for review. Skip zero opening amounts. Resolve clients and active currencies in the target context. Deduplicate again by resolved holder and reward, including shared balances across branches. Hold possible shared collisions until ownership is clear. A nonzero balance or evidence of an earlier import requires reconciliation.
3. Preview source key, role, branch, holder when known, reward, expected starting balance, amount, operation day and comment. Report totals per currency, skipped rows and conflicts. Keep personal data out of diagnostics. For a requested pilot, verify one authorized row and wait for permission covering the remainder. For an authorized batch verify the first row before continuing sequentially.
4. Recheck each baseline, apply once and compare the new ledger UID and balance. Record verified keys and amounts separately from pending ones. On resume exclude verified rows, reconcile unknown outcomes and recheck totals. Never reset a nonzero balance to make an import pass.

Example: rows `007` and `7` are distinct. If both resolve to the same holder and currency, hold both. A different child with a confirmed zero balance can proceed independently when partial work is authorized.
