# Graph operations and activation

Validate each example against the current Master schema. Use the returned Relay ID for `node` and the numeric UID for business inputs that expect it. Expand the snapshot for all fields used by the action kinds being edited.

```graphql
query WorkflowSnapshot($id: ID!) {
  node(id: $id) {
    ... on Workflow {
      uid name kind workflowObjectKind isActive isSingleRun condition
      conditionFilter { uid modelKind expression }
      actions {
        uid kind condition otherActionId
        conditionFilter { uid modelKind expression }
        parentAction { prevActionId subjectId resStatus resFilter }
        sendingTemplate { uid target buttons { label url style } }
        bonusCurrency { uid name }
        bonusCurrencyAmount bonusCurrencyUnitPercent
      }
      workflowDiagnostic {
        problems { conditionErrors conditionWarnings }
        actions { actionId problems { conditionErrors conditionWarnings } }
      }
    }
  }
}
```

## Create or transfer

- Resolve a requested folder path through `viewer.academicFolders(repo: "workflows")` by UID and parent. `createWorkflow` takes `input.patch` with `name`, `triggerKind` and explicit `isActive: false`. Set `folderId` for a folder, omit for the root. Use `isSingleRun: false` for an ordinary workflow. Preserve an intended single-run mode. The editor's initial `OrderStatus` is a starting point, not the user's trigger. For condition entry set `triggerKind: Condition` and `triggerCondition` with the correct model. Verify `kind`, `workflowObjectKind` and `condition` before building steps.
- For a same-school duplicate inspect `copyWorkflow(input: {sourceWorkflowId: …})` first. It copies inactive with the original folder and mode. Check cloned filters, templates and any reused document templates. To move via `updateWorkflow` use `patch.folderId` or `folderIdReset: true` to clear. For a transfer across schools resolve dependencies again under each authorized context. Never carry source IDs into the destination by coincidence.
- When rebuilding, map old → new workflow, filter, template, action and business IDs. For independent templates use `addSendingTemplate` with `isShared: false` and `modelGid` like `Workflow:<new uid>`. Check `modelGids`, target, channels, content, media, subjects and buttons. A message on `ChatMessage` can target `MasterClient`. Reuse an existing compatible template only when shared behavior is intended. Inspect all consumers before `changeSendingTemplate` or `changeExpressionFilter`.

## Conditions and links

Workflow and action conditions are JSON strings wrapping `{model, exp}`. An `ExpressionFilter.expression` contains the tree alone. For `addExpressionFilter` resolve name, modelKind, purpose and expression. Preserve `operator`, `childs`, `isNot`, atom field, function and typed arguments, including nested filter references. Schema validation cannot check the meaning of arbitrary JSON. Use a compatible editor expression. Inlining a referenced filter freezes its current rules and changes future behavior.

```graphql
mutation AddWorkflowStep($input: CreateWorkflowActionInput!) {
  createWorkflowAction(input: $input) { workflowAction { uid kind } }
}
```

Create with `input.workflowId` and `patch`. Update with `updateWorkflowAction` using `input.id` and a complete applicable patch rebuilt from the fresh action. Map nested objects to input IDs, retain recipients, waiting, delays, conditions and kind-specific data. Use an empty string only to deliberately clear an action condition. Omitting the parent fields can turn a child into a root.

| Saved parentAction | Child patch | Check |
| --- | --- | --- |
| prevActionId | prevActionId | Actual predecessor in this workflow |
| subjectId | prevSubjectId | Parent's template for message branches or task subject for tasks |
| resStatus | prevResStatus | Exact string for this parent and event |
| resFilter | prevResFilter | Preserve the result filter independently of the action condition |

Create parents before children. For ordinary success/failure check `"true"` / `"false"`. For `Message` distinguish transport `Sent` or `Delivered` from answer `"true"` or timeout `"false"`. For a task check the actual completion status. Do not infer completion from an action name. Siblings have no guaranteed sequence. Set `RunOtherAction.otherActionId` only once the destination exists. Check loop exits and avoid children under `RunPrevAction`.

## Activation and live edits

1. Check roots and diagnostics first. For activation read `entitiesSuitableStat` and `entitiesRejectedManualStat` on the workflow. Compare `entitiesCount`, `maxSuitableEntitiesForActivation` and `jobsStat { tasksCount messagesCount }`. The preview sentinel `101` means more than 100, not an exact audience size. Treat a capped count as a lower bound. Explain immediate jobs and resolve separately whether to include current matches and previously skipped objects. Check their selected total against the limit.
2. On authorized activation send `updateWorkflow` with `input.id`, `patch: {isActive: true}` and sibling flags `isRejectSuitableEntities` (true skips current matches) and `isUnRejectSuitableEntities` (true re-admits previously skipped). Never assume omitted flags mean future only.
3. Before changing an active Condition entry, preview the proposed wrapped JSON with `viewer.workflowEntitiesSuitableStat(workflowId:, condition:)`. Check the limit on all matches even for future-only processing. For existing matches resolve `input.activeConditionChange` as `OnlyNew` or `IncludeSuitable`. Omission may stop the workflow. Re-read activation and entry after saving.
4. A failed preview leaves impact unknown. Do not infer zero or run automatically. For actual execution inspect `conditionSchedule` and relevant `viewer.workflowActionLogs` by time, object, result and error, then check the intended effect separately. A schedule may remain on a disabled workflow or be absent for message triggers.
