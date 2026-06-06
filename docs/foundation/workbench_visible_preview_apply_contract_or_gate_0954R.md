# 0954R Workbench Visible Preview Apply Contract Or Gate

## Stage

- stage_id: 0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE
- line_id: 0954_RENDER_LINE
- stage_type: apply_contract_or_hold_gate
- previous_stage: 0954Q_WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT
- previous_status: WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS
- final_status: HOLD
- final_decision: HOLD_OR_NEED_NARROWER_APPLY_CONTRACT
- apply_allowed_next: false
- next_stage: 0954S_WORKBENCH_VISIBLE_PREVIEW_READONLY_APPLY
- next_stage_requires_explicit_decision: true

## Purpose

0954R decides whether 0954Q provides enough evidence to enter a visible workbench preview readonly apply. It does not perform visible UI apply.

0954R keeps the current state on hold because the existing 0954Q evidence proves scope boundaries, but does not yet prove that a visible preview apply can be performed without touching or destabilizing `index.html`, frontend runtime, or componentGrid behavior.

## Decision

- allow_enter_0954S_visible_preview_readonly_apply=false
- apply_allowed_next=false
- final_decision=HOLD_OR_NEED_NARROWER_APPLY_CONTRACT
- reason=0954Q proves scope only; no narrow apply contract proves stable workbench mount strategy.

0954S may only be opened after explicit user decision. If opened, 0954S must be a narrow readonly apply contract or preflight package before any visible UI apply. 0954R grants no apply permission.

## Required Decision Questions

| question | decision |
| --- | --- |
| 是否允许进入 0954S visible preview readonly apply | false |
| 是否需要触碰 index.html | unresolved_for_apply; not allowed in 0954R |
| 是否需要触碰 frontend runtime | unresolved_for_apply; not allowed in 0954R |
| 是否需要触碰 componentGrid | unresolved_for_apply; not allowed in 0954R |
| 是否允许创建 visible UI bridge | false |
| 是否允许 route/import | false |
| 是否保持 candidate actions inert | true |
| 是否仍禁止 active render plan / executable actions | true |

## Locked Boundary Flags

- apply_performed=false
- visible_ui_apply_performed=false
- visible_ui_bridge_created=false
- route_created=false
- import_created=false
- index_html_modified=false
- frontend_runtime_modified=false
- component_grid_behavior_changed=false
- backend_modified=false
- provider_modified=false
- memory_modified=false
- endpoint_created=false
- server_deploy=false
- provider_called=false
- memory_read=false
- memory_write=false
- feishu_read=false
- feishu_writeback=false
- formal_scoring=false
- formal_export=false
- active_render_plan_created=false
- candidate_actions_made_executable=false
- inactive_actions_made_executable=false
- runtime_adapter_executed=false

## Source Evidence

0954R references:

- 0954Q scope contract PASS.
- 0954P readonly seal SEALED.
- 0954N readonly apply PASS.
- 0954O readonly smoke PASS.
- sealed candidate asset path: `frontend/workbench/preview_bridge_candidates/art_render_blocks_readonly_preview_candidate_0954N.json`.

0954P and the sealed asset confirm the asset is readonly, actions are inert, and runtime/provider/memory/backend boundaries are false. They do not prove a visible workbench mount path is safe.

## Narrower Contract Required Before Apply

Before any future visible apply, a narrower contract must explicitly decide:

- exact target surface or container;
- whether `index.html` can be modified;
- whether frontend runtime or componentGrid can be modified;
- whether the sealed asset is copied, referenced, or transformed;
- how action inertness is preserved in the visible surface;
- visual smoke requirements;
- rollback/removal path;
- forbidden path scan and ZIP evidence scope.

## Forbidden Work In 0954R

- No visible UI apply.
- No `index.html` modification.
- No frontend runtime modification.
- No componentGrid modification.
- No backend/provider/memory/endpoint/server modification.
- No Feishu/student/.env/token/secret read.
- No active render plan creation.
- No executable candidate actions.
- No provider call.
- No memory read/write.
- No scoring/export/deploy.
- No unrelated 0954/0955 repair.

## Acceptance Markers

- py_compile PASS
- validator no-arg PASS
- validator --root PASS
- ZIP clean paths
- manifest_minus_zip=[]
- zip_minus_manifest=[]
- final_status=HOLD
- apply_performed=false
- visible_ui_apply_performed=false
- index_html_modified=false
- frontend_runtime_modified=false
- component_grid_behavior_changed=false
- provider_called=false
- memory_read=false
- memory_write=false
- active_render_plan_created=false
- candidate_actions_made_executable=false
- next_stage_requires_explicit_decision=true
