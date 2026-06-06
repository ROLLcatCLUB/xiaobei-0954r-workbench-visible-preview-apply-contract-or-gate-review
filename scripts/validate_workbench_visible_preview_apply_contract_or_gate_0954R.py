#!/usr/bin/env python3
import argparse
import json
import py_compile
import sys
import zipfile
from pathlib import Path


STAGE_ID = "0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE"
FINAL_STATUS = "HOLD"
FINAL_DECISION = "HOLD_OR_NEED_NARROWER_APPLY_CONTRACT"
NEXT_STAGE = "0954S_WORKBENCH_VISIBLE_PREVIEW_READONLY_APPLY"
MARKER = "ALL_0954R_WORKBENCH_VISIBLE_PREVIEW_APPLY_CONTRACT_OR_GATE_CHECKS_OK"

REQUIRED_FILES = [
    "docs/foundation/workbench_visible_preview_apply_contract_or_gate_0954R.md",
    "docs/foundation/workbench_visible_preview_apply_contract_or_gate_0954R.json",
    "docs/audit/workbench_visible_preview_apply_contract_or_gate_0954R_report.md",
    "docs/audit/workbench_visible_preview_apply_contract_or_gate_0954R_result.json",
    "docs/audit/workbench_visible_preview_apply_contract_or_gate_0954R_checklist.json",
    "scripts/validate_workbench_visible_preview_apply_contract_or_gate_0954R.py",
    "docs/audit_packages/workbench_visible_preview_apply_contract_or_gate_0954R_manifest.json",
]

ZIP_PATH = "docs/audit_packages/workbench_visible_preview_apply_contract_or_gate_0954R.zip"
SEALED_ASSET = "frontend/workbench/preview_bridge_candidates/art_render_blocks_readonly_preview_candidate_0954N.json"

FALSE_FLAGS = [
    "apply_performed",
    "visible_ui_apply_performed",
    "visible_ui_bridge_created",
    "route_created",
    "import_created",
    "index_html_modified",
    "frontend_runtime_modified",
    "component_grid_behavior_changed",
    "backend_modified",
    "provider_modified",
    "memory_modified",
    "endpoint_created",
    "server_deploy",
    "provider_called",
    "memory_read",
    "memory_write",
    "feishu_read",
    "feishu_writeback",
    "student_data_read",
    "env_secret_read",
    "formal_scoring",
    "formal_export",
    "active_render_plan_created",
    "candidate_actions_made_executable",
    "inactive_actions_made_executable",
    "runtime_adapter_executed",
]

FORBIDDEN_ZIP_PREFIXES = (
    "frontend/",
    "backend/",
    "provider/",
    "memory/",
    "runtime/",
    "endpoint/",
    "server/",
)


def fail(message: str) -> None:
    print(f"0954R_VALIDATION_FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_text(root: Path, rel: str) -> str:
    path = root / rel
    if not path.exists():
        fail(f"missing required file: {rel}")
    return path.read_text(encoding="utf-8")


def load_json(root: Path, rel: str):
    path = root / rel
    if not path.exists():
        fail(f"missing required json: {rel}")
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        fail(f"invalid json {rel}: {exc}")


def assert_required_files(root: Path) -> None:
    for rel in REQUIRED_FILES:
        if not (root / rel).exists():
            fail(f"missing required file: {rel}")


def assert_py_compile(root: Path) -> None:
    try:
        py_compile.compile(str(root / "scripts/validate_workbench_visible_preview_apply_contract_or_gate_0954R.py"), doraise=True)
    except py_compile.PyCompileError as exc:
        fail(f"py_compile failed: {exc}")


def assert_md(root: Path) -> None:
    text = read_text(root, "docs/foundation/workbench_visible_preview_apply_contract_or_gate_0954R.md")
    required_terms = [
        STAGE_ID,
        "final_status: HOLD",
        "final_decision: HOLD_OR_NEED_NARROWER_APPLY_CONTRACT",
        "apply_allowed_next: false",
        f"next_stage: {NEXT_STAGE}",
        "next_stage_requires_explicit_decision: true",
        "does not perform visible UI apply",
        "allow_enter_0954S_visible_preview_readonly_apply=false",
        "visible_ui_bridge_created=false",
        "route_created=false",
        "import_created=false",
        "index_html_modified=false",
        "frontend_runtime_modified=false",
        "component_grid_behavior_changed=false",
        "provider_called=false",
        "memory_read=false",
        "memory_write=false",
        "active_render_plan_created=false",
        "candidate_actions_made_executable=false",
        "manifest_minus_zip=[]",
        "zip_minus_manifest=[]",
    ]
    for term in required_terms:
        if term not in text:
            fail(f"md missing term: {term}")
    forbidden = [
        "visible_ui_apply_performed=true",
        "apply_allowed_next: true",
        "index_html_modified=true",
        "candidate_actions_made_executable=true",
    ]
    for term in forbidden:
        if term in text:
            fail(f"md contains forbidden term: {term}")


def assert_payload_common(name: str, payload: dict) -> None:
    if payload.get("stage_id") != STAGE_ID:
        fail(f"{name} stage_id mismatch")
    if payload.get("final_status") != FINAL_STATUS:
        fail(f"{name} final_status mismatch")
    if payload.get("final_decision") != FINAL_DECISION:
        fail(f"{name} final_decision mismatch")
    if payload.get("apply_allowed_next") is not False:
        fail(f"{name} apply_allowed_next must be false")
    if payload.get("recommended_next_stage") != NEXT_STAGE:
        fail(f"{name} next stage mismatch")
    if payload.get("next_stage_requires_explicit_decision") is not True:
        fail(f"{name} next_stage_requires_explicit_decision must be true")


def assert_json_payloads(root: Path) -> None:
    contract = load_json(root, "docs/foundation/workbench_visible_preview_apply_contract_or_gate_0954R.json")
    result = load_json(root, "docs/audit/workbench_visible_preview_apply_contract_or_gate_0954R_result.json")
    checklist = load_json(root, "docs/audit/workbench_visible_preview_apply_contract_or_gate_0954R_checklist.json")
    manifest = load_json(root, "docs/audit_packages/workbench_visible_preview_apply_contract_or_gate_0954R_manifest.json")

    for name, payload in [("contract", contract), ("result", result), ("manifest", manifest)]:
        assert_payload_common(name, payload)

    basis = contract.get("decision_basis", {})
    if basis.get("stable_visible_mount_strategy_proven") is not False:
        fail("stable_visible_mount_strategy_proven must be false")
    if basis.get("index_runtime_component_grid_touch_policy_resolved") is not False:
        fail("index/runtime/componentGrid policy must be unresolved")
    if basis.get("sealed_candidate_asset") != SEALED_ASSET:
        fail("sealed candidate asset mismatch")

    questions = contract.get("decision_questions", {})
    if questions.get("allow_enter_0954S_visible_preview_readonly_apply") is not False:
        fail("allow_enter_0954S must be false")
    if questions.get("visible_ui_bridge_allowed") is not False:
        fail("visible UI bridge must not be allowed")
    if questions.get("route_import_allowed") is not False:
        fail("route/import must not be allowed")
    if questions.get("candidate_actions_remain_inert") is not True:
        fail("candidate actions must remain inert")
    if questions.get("active_render_plan_still_forbidden") is not True:
        fail("active render plan must stay forbidden")
    if questions.get("executable_actions_still_forbidden") is not True:
        fail("executable actions must stay forbidden")

    for source_name, flags in [
        ("contract", contract.get("boundary_flags", {})),
        ("manifest", manifest.get("boundary_summary", {})),
    ]:
        for key in FALSE_FLAGS:
            if flags.get(key) is not False:
                fail(f"{source_name} boundary flag must be false: {key}")
    for key in FALSE_FLAGS:
        if result.get(key) is not False:
            fail(f"result flag must be false: {key}")

    checks = checklist.get("checks", [])
    if len(checks) < 7 or any(item.get("status") != "PASS" for item in checks):
        fail("checklist must include PASS checks")

    if manifest.get("zip_entry_count") != 7:
        fail("manifest zip_entry_count must be 7")
    if manifest.get("zip_entries") != REQUIRED_FILES:
        fail("manifest zip_entries mismatch")
    if manifest.get("manifest_minus_zip") != [] or manifest.get("zip_minus_manifest") != []:
        fail("manifest zip diff fields must be empty")


def assert_report(root: Path) -> None:
    report = read_text(root, "docs/audit/workbench_visible_preview_apply_contract_or_gate_0954R_report.md")
    for term in [
        "final_status: HOLD",
        "final_decision: HOLD_OR_NEED_NARROWER_APPLY_CONTRACT",
        "apply_allowed_next: false",
        "boundary_status: PASS",
        f"next_stage: {NEXT_STAGE}",
        "next_stage_requires_explicit_decision: true",
        "0954R does not allow immediate entry",
        "visible_ui_apply_performed=false",
        "index_html_modified=false",
        "frontend_runtime_modified=false",
        "component_grid_behavior_changed=false",
        "provider_called=false",
        "memory_read=false",
        "memory_write=false",
        "active_render_plan_created=false",
        "candidate_actions_made_executable=false",
        MARKER,
    ]:
        if term not in report:
            fail(f"report missing term: {term}")


def assert_prior_evidence_if_present(root: Path) -> None:
    q_result = root / "docs/audit/workbench_visible_preview_scope_contract_0954Q_result.json"
    p_result = root / "docs/audit/art_render_block_preview_bridge_readonly_seal_0954P_result.json"
    candidate = root / SEALED_ASSET

    if q_result.exists():
        q = load_json(root, "docs/audit/workbench_visible_preview_scope_contract_0954Q_result.json")
        if q.get("final_status") != "WORKBENCH_VISIBLE_PREVIEW_SCOPE_CONTRACT_PASS":
            fail("0954Q evidence not PASS")
        if q.get("visible_preview_apply_allowed_now") is not False:
            fail("0954Q must not allow visible apply now")
        if q.get("next_stage_requires_explicit_decision") is not True:
            fail("0954Q next stage must require explicit decision")

    if p_result.exists():
        p = load_json(root, "docs/audit/art_render_block_preview_bridge_readonly_seal_0954P_result.json")
        if p.get("final_status") != "ART_RENDER_BLOCK_PREVIEW_BRIDGE_READONLY_SEALED":
            fail("0954P evidence not sealed")
        if p.get("sealed_asset") != SEALED_ASSET:
            fail("0954P sealed asset mismatch")
        for key in ["runtime_import_allowed", "active_render_allowed", "provider_called", "memory_read", "memory_write", "index_html_modified", "frontend_runtime_modified", "component_grid_behavior_changed", "inactive_actions_made_executable"]:
            if p.get(key) is not False:
                fail(f"0954P boundary flag must be false: {key}")

    if candidate.exists():
        c = load_json(root, SEALED_ASSET)
        if c.get("readonly_preview_candidate") is not True:
            fail("candidate asset must be readonly preview candidate")
        actions_policy = c.get("actions_policy", {})
        if actions_policy.get("all_actions_inert_descriptors") is not True:
            fail("candidate actions must be inert descriptors")
        if actions_policy.get("required_executes_runtime") is not False:
            fail("candidate actions must not execute runtime")


def assert_zip(root: Path) -> None:
    zip_path = root / ZIP_PATH
    if not zip_path.exists():
        fail(f"zip missing: {ZIP_PATH}")
    with zipfile.ZipFile(zip_path, "r") as archive:
        names = archive.namelist()
    if len(names) != 7:
        fail(f"ZIP_ENTRY_COUNT expected 7, got {len(names)}")
    if any(name.startswith("/") or "\\" in name or ".." in Path(name).parts for name in names):
        fail("zip contains unclean path")
    for name in names:
        if name.lower().startswith(FORBIDDEN_ZIP_PREFIXES):
            fail(f"zip contains forbidden runtime path: {name}")
    manifest = load_json(root, "docs/audit_packages/workbench_visible_preview_apply_contract_or_gate_0954R_manifest.json")
    manifest_entries = manifest.get("zip_entries", [])
    manifest_minus_zip = sorted(set(manifest_entries) - set(names))
    zip_minus_manifest = sorted(set(names) - set(manifest_entries))
    if manifest_minus_zip:
        fail(f"manifest_minus_zip={manifest_minus_zip}")
    if zip_minus_manifest:
        fail(f"zip_minus_manifest={zip_minus_manifest}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=".", help="repository or extracted package root")
    args = parser.parse_args()
    root = Path(args.root).resolve()
    assert_required_files(root)
    assert_py_compile(root)
    assert_md(root)
    assert_json_payloads(root)
    assert_report(root)
    assert_prior_evidence_if_present(root)
    assert_zip(root)
    print(MARKER)


if __name__ == "__main__":
    main()
