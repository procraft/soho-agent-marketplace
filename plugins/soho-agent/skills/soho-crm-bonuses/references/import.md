# Opening balances

Follow [batch execution](../../soho-graphql/references/batches.md) and [manual adjustment](../SKILL.md). Preserve source files. Detect delimiter, quoting, encoding and decimal separator before parsing. A legacy export can be a quoted Windows-1251 TSV despite the CSV extension.

1. Keep source keys as strings including leading zeros. For a child mapping join `ID` exactly to `Старый ID ребёнка` and take `ID SoHo ребёнка`. Never substitute `ID SoHo родителя`. For missing client records use [client import](../../soho-crm-client-import/SKILL.md) only within the requested scope.
2. Separate unmatched, duplicate, ambiguous, invalid, negative and overprecision rows for review. Skip zero opening amounts. Resolve clients and active currencies in the target context. Deduplicate again by resolved holder and reward, including shared balances across branches. Hold possible shared collisions until ownership is clear. A nonzero balance or evidence of an earlier import requires reconciliation.
3. Preview source key, role, branch, holder when known, reward, expected starting balance, amount, operation day and comment. Report totals per currency, skipped rows and conflicts. Keep personal data out of diagnostics. For a requested pilot, verify one authorized row and wait for permission covering the remainder. For an authorized batch verify the first row before continuing sequentially.
4. Recheck each baseline, apply once and compare the new ledger UID and balance. Record verified keys and amounts separately from pending ones. On resume exclude verified rows, reconcile unknown outcomes and recheck totals. Never reset a nonzero balance to make an import pass.

Example: rows `007` and `7` are distinct. If both resolve to the same holder and currency, hold both. A different child with a confirmed zero balance can proceed independently when partial work is authorized.
