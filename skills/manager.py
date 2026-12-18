"""High-level skill management."""

from __future__ import annotations

import re
from typing import Dict, List, Optional, Sequence

from moonshine.moonshine_constants import MoonshinePaths
from moonshine.storage.skill_store import SkillDefinition, SkillStore
from moonshine.utils import append_jsonl, shorten, utc_now


NEURAL_NETWORK_AGENT_SLUG = "neural-network-functions-researcher"
NEURAL_NETWORK_SKILL_SUFFIX = "-neural-network-functions"

# Curated trigger phrases for the installed (project-specific) skills. Each phrase is
# matched as a case-insensitive substring of the current turn's task text (user message
# plus the research workflow's next_action / focus / blocker). A skill auto-injects its
# full SKILL.md body into the system prompt when any phrase hits, so the agent no longer
# has to remember to call load_skill_definition for its most failure-prone disciplines.
#
# Intentionally limited to skills the agent has NEVER loaded on its own (counts from
# skills/audit/events.jsonl). Skills the agent already reaches for via load_skill_definition
# are excluded to avoid redundant, token-wasting injection:
#   noncommutative-algebra-correctness (5), verification-submission-discipline (5),
#   reduction-correctness (2), literature-first-discipline (2),
#   target-scope-discipline (1), verification-reconciliation (1).
SKILL_TRIGGER_KEYWORDS: Dict[str, List[str]] = {
    "computational-enumeration-hygiene": [
        "enumeration", "enumerate", "census", "multiset", "brute force",
        "combinatorial search", "count the",
    ],
    "conclusion-signature-dedup": [
        "dedup", "deduplicate", "near-duplicate", "conclusion signature",
        "conflict", "contradict", "reconcile contradict",
    ],
    "failed-path-retrieval": [
        "failed path", "failed_path", "do-not-reuse", "do not reuse",
        "retrieve failed", "already tried", "re-invoke",
    ],
    "generic-argument-discipline": [
        "generic choice", "generic argument", "covering argument",
        "characteristic", "char f", "field characteristic", "genericity",
    ],
    "group-identification-invariant": [
        "group identification", "identify the group", "abelianization",
        "isomorphic", "isomorphism", "proper power", "relator",
    ],
    "submission-closure": [
        "hand-proved", "hand proved", "unsubmitted", "to be submitted",
        "closure", "submit the lemma",
    ],
    "no-deferral-bookkeeping": [
        "bookkeeping", "defer", "memory empty", "write the record",
        "record owed", "owed", "deferral",
    ],
}

# Skills the agent already loads on its own via `load_skill_definition` (counts from
# skills/audit/events.jsonl). Auto-injection is deliberately skipped for these to avoid
# redundant, token-wasting injection -- the agent reaches for them without prompting.
SKILL_AUTO_INJECT_EXCLUDED = frozenset(
    {
        "noncommutative-algebra-correctness",
        "verification-submission-discipline",
        "reduction-correctness",
        "literature-first-discipline",
        "target-scope-discipline",
        "verification-reconciliation",
    }
)

# Generic / meta tokens that must not become auto-derived trigger phrases: project names,
# runtime scaffolding, and words shared across many skills. Dropping these keeps tag-derived
# triggers from firing several skills at once on a single generic word.
SKILL_TRIGGER_STOPWORDS = frozenset(
    {
        "kaplansky",
        "skill",
        "skills",
        "research",
        "memory",
        "verification",
        "correctness",
        "discipline",
        "math",
        "mathematical",
        "mathematics",
        "proof",
        "theorem",
        "lemma",
        "problem",
        "closure",
        "reconcile",
        "submission",
        "bookkeeping",
        "records",
        "lifecycle",
        "sets",
        "search",
        "computation",
        "algebra",
        "field",
    }
)


def _derive_trigger_phrases(definition: SkillDefinition) -> List[str]:
    """Derive keyword triggers from a skill's own tags and title.

    This is the fallback for installed skills that have no curated entry in
    `SKILL_TRIGGER_KEYWORDS`, so a newly installed skill becomes auto-matchable without a
    manual edit. Tags are the richest source; multi-word and hyphenated tags are kept whole
    as phrases (e.g. "hand proved", "failed path") while their individual tokens are also
    added for single-word matches. Title words are added only at >= 4 characters.
    """
    phrases: List[str] = []
    seen = set()

    def add(phrase: str) -> None:
        normalized = re.sub(r"[-_]+", " ", str(phrase or "")).strip().lower()
        normalized = " ".join(normalized.split())
        if not normalized or normalized in seen or normalized in SKILL_TRIGGER_STOPWORDS:
            return
        seen.add(normalized)
        phrases.append(normalized)

    for raw in definition.tags:
        tag = str(raw or "").strip()
        if not tag:
            continue
        add(tag)
        for token in re.findall(r"[a-z0-9]+", tag.lower()):
            if len(token) >= 4:
                add(token)
    for token in re.findall(r"[a-z0-9]+", str(definition.title or "").lower()):
        if len(token) >= 4:
            add(token)
    return phrases


class SkillManager(object):
    """Wrap the markdown-backed skill store with prompt-oriented helpers."""

    def __init__(self, paths: MoonshinePaths):
        self.paths = paths
        self.store = SkillStore(paths)
        from moonshine.skills.skill_manage import SkillFileManager

        self.file_manager = SkillFileManager(paths)

    def list_skills(self) -> Dict[str, List[Dict[str, str]]]:
        """Return the lightweight skill registry."""
        return self.store.list_skills()

    def list_skill_definitions(self) -> Dict[str, List[SkillDefinition]]:
        """Return full skill definitions."""
        return self.store.list_skill_definitions()

    def get_skill(self, slug: str) -> Optional[SkillDefinition]:
        """Return a skill definition by slug."""
        return self.store.get_skill(slug)

    def record_load(self, slug: str, session_id: str = "", project_slug: str = "") -> None:
        """Record on-demand skill loading for traceability."""
        self.file_manager.record_load(slug=slug, session_id=session_id, project_slug=project_slug)

    def create_skill(
        self,
        *,
        slug: str,
        title: str,
        description: str,
        body: str = "",
        category: str = "installed",
        tags: Optional[List[str]] = None,
        overwrite: bool = False,
        summary: object = None,
        execution_steps: object = None,
        tool_calls: object = None,
        file_references: object = None,
        compatibility: str = "",
        allowed_tools: object = None,
        purpose: object = None,
        when_to_use: object = None,
        inputs: object = None,
        workflow: object = None,
        checklist: object = None,
        output_contract: object = None,
        examples: object = None,
        notes: object = None,
    ) -> Dict[str, object]:
        """Create an installed skill file."""
        return self.file_manager.create_skill(
            slug=slug,
            title=title,
            description=description,
            body=body,
            category=category,
            tags=tags,
            overwrite=overwrite,
            summary=summary,
            execution_steps=execution_steps,
            tool_calls=tool_calls,
            file_references=file_references,
            compatibility=compatibility,
            allowed_tools=allowed_tools,
            purpose=purpose,
            when_to_use=when_to_use,
            inputs=inputs,
            workflow=workflow,
            checklist=checklist,
            output_contract=output_contract,
            examples=examples,
            notes=notes,
        )

    def patch_skill(self, *, slug: str, old_text: str, new_text: str, replace_all: bool = False) -> Dict[str, object]:
        """Patch an installed skill file."""
        return self.file_manager.patch_skill(
            slug=slug,
            old_text=old_text,
            new_text=new_text,
            replace_all=replace_all,
        )

    def edit_skill(
        self,
        *,
        slug: str,
        title: Optional[str] = None,
        description: Optional[str] = None,
        body: Optional[str] = None,
        category: Optional[str] = None,
        tags: Optional[List[str]] = None,
        summary: object = None,
        execution_steps: object = None,
        tool_calls: object = None,
        file_references: object = None,
        compatibility: Optional[str] = None,
        allowed_tools: object = None,
        purpose: object = None,
        when_to_use: object = None,
        inputs: object = None,
        workflow: object = None,
        checklist: object = None,
        output_contract: object = None,
        examples: object = None,
        notes: object = None,
    ) -> Dict[str, object]:
        """Edit an installed skill file."""
        return self.file_manager.edit_skill(
            slug=slug,
            title=title,
            description=description,
            body=body,
            category=category,
            tags=tags,
            summary=summary,
            execution_steps=execution_steps,
            tool_calls=tool_calls,
            file_references=file_references,
            compatibility=compatibility,
            allowed_tools=allowed_tools,
            purpose=purpose,
            when_to_use=when_to_use,
            inputs=inputs,
            workflow=workflow,
            checklist=checklist,
            output_contract=output_contract,
            examples=examples,
            notes=notes,
        )

    def delete_skill(self, *, slug: str) -> Dict[str, object]:
        """Delete an installed skill."""
        return self.file_manager.delete_skill(slug=slug)

    def write_skill_file(self, *, slug: str, relative_path: str, content: str) -> Dict[str, object]:
        """Write an auxiliary file into a skill directory."""
        return self.file_manager.write_skill_file(slug=slug, relative_path=relative_path, content=content)

    def delete_skill_file(self, *, slug: str, relative_path: str) -> Dict[str, object]:
        """Delete an auxiliary file from a skill directory."""
        return self.file_manager.delete_skill_file(slug=slug, relative_path=relative_path)

    def _agent_filtered_items(
        self,
        items: Sequence[SkillDefinition],
        *,
        all_items: Sequence[SkillDefinition],
        agent_slug: str = "",
    ) -> List[SkillDefinition]:
        """Return skills appropriate for the active agent profile."""
        resolved_agent = str(agent_slug or "").strip()
        domain_suffix = NEURAL_NETWORK_SKILL_SUFFIX
        domain_base_slugs = {
            item.slug[: -len(domain_suffix)]
            for item in all_items
            if item.slug.endswith(domain_suffix)
        }
        if resolved_agent == NEURAL_NETWORK_AGENT_SLUG:
            return [
                item
                for item in items
                if item.slug.endswith(domain_suffix) or item.slug not in domain_base_slugs
            ]
        return [item for item in items if not item.slug.endswith(domain_suffix)]

    def list_exposed_skill_definitions(
        self,
        *,
        include: Optional[Sequence[str]] = None,
        exclude: Optional[Sequence[str]] = None,
        agent_slug: str = "",
    ) -> List[SkillDefinition]:
        """Return skill definitions visible to the active agent and exposure settings."""
        collected = self.store.list_skill_definitions()
        all_items = [
            item
            for item in (collected["builtin"] + collected["installed"])
            if str(item.category).strip().lower() != "internal"
        ]
        include_set = {str(item).strip() for item in list(include or []) if str(item).strip()}
        exclude_set = {str(item).strip() for item in list(exclude or []) if str(item).strip()}
        items = [
            item
            for item in all_items
            if (not include_set or item.slug in include_set)
            and item.slug not in exclude_set
        ]
        return self._agent_filtered_items(items, all_items=all_items, agent_slug=agent_slug)

    def is_skill_exposed(
        self,
        slug: str,
        *,
        include: Optional[Sequence[str]] = None,
        exclude: Optional[Sequence[str]] = None,
        agent_slug: str = "",
    ) -> bool:
        """Return whether a skill may be surfaced or loaded for the active agent."""
        target = str(slug or "").strip()
        return any(
            item.slug == target
            for item in self.list_exposed_skill_definitions(
                include=include,
                exclude=exclude,
                agent_slug=agent_slug,
            )
        )

    def build_prompt_index(
        self,
        limit: int = 64,
        *,
        include: Optional[Sequence[str]] = None,
        exclude: Optional[Sequence[str]] = None,
        agent_slug: str = "",
    ) -> str:
        """Build a compact skill summary for the system prompt."""
        items = self.list_exposed_skill_definitions(
            include=include,
            exclude=exclude,
            agent_slug=agent_slug,
        )
        if not items:
            return ""
        effective_limit = max(0, int(limit or 0))
        shown_items = items if effective_limit <= 0 else items[:effective_limit]
        lines = ["Available skills (short descriptions and usage guidance; load and use a matching skill for nontrivial matching tasks):"]
        for item in shown_items:
            usage = self._usage_hint(item)
            suffix = " Usage: %s" % usage if usage else ""
            lines.append("- %s: %s%s" % (item.slug, item.description or item.title, suffix))
        if effective_limit > 0 and len(items) > effective_limit:
            lines.append("- ... plus %s more skills" % (len(items) - effective_limit))
        lines.append("If a current nontrivial task matches a skill's guidance, call load_skill_definition for that skill before relying on its detailed workflow.")
        return "\n".join(lines)

    def build_skill_auto_injection(
        self,
        text: str,
        *,
        include: Optional[Sequence[str]] = None,
        exclude: Optional[Sequence[str]] = None,
        agent_slug: str = "",
        limit: int = 3,
        session_id: str = "",
        project_slug: str = "",
    ) -> str:
        """Auto-inject the full bodies of installed skills whose trigger keywords match.

        This is a lightweight counterpart to the on-demand `load_skill_definition` tool:
        installed (project-specific) discipline skills are rarely loaded by the agent, so
        when the current turn's task text matches a skill's trigger phrases (curated in
        `SKILL_TRIGGER_KEYWORDS`, or derived from its tags/title when no curated entry
        exists) the full SKILL.md body is injected straight into the system prompt, removing
        the agent's obligation to notice and load it. Only `source == "installed"` skills
        are considered, and skills the agent already loads on its own are excluded to avoid
        redundant, token-wasting injection.
        """
        normalized_text = " ".join(str(text or "").strip().lower().split())
        if not normalized_text:
            return ""
        exposed = self.list_exposed_skill_definitions(
            include=include,
            exclude=exclude,
            agent_slug=agent_slug,
        )
        installed = [
            item
            for item in exposed
            if str(item.source or "").strip() == "installed"
            and item.slug not in SKILL_AUTO_INJECT_EXCLUDED
        ]
        scored: List[Dict[str, object]] = []
        for definition in installed:
            curated = SKILL_TRIGGER_KEYWORDS.get(definition.slug)
            if curated is not None:
                phrases = [str(p).strip().lower() for p in curated if str(p).strip()]
            else:
                phrases = _derive_trigger_phrases(definition)
            matched = [phrase for phrase in phrases if phrase and phrase in normalized_text]
            hits = len(matched)
            if hits > 0:
                scored.append({"definition": definition, "hits": hits, "matched": matched})
        if not scored:
            return ""
        scored.sort(key=lambda item: (-int(item["hits"]), str(item["definition"].slug)))
        effective_limit = max(1, int(limit or 1))
        selected = [item["definition"] for item in scored[:effective_limit]]
        selected_slugs = {definition.slug for definition in selected}
        # Record every keyword hit (not just the injected subset) so trigger tuning is
        # observable from skills/audit/events.jsonl instead of a silent no-op.
        for item in scored:
            definition = item["definition"]
            append_jsonl(
                self.paths.skills_audit_log,
                {
                    "event": "skill_auto_inject",
                    "slug": definition.slug,
                    "hits": int(item["hits"]),
                    "matched_keywords": list(item["matched"]),
                    "injected": definition.slug in selected_slugs,
                    "session_id": str(session_id or ""),
                    "project_slug": str(project_slug or ""),
                    "text_snippet": normalized_text[:300],
                    "created_at": utc_now(),
                },
            )
        blocks = [
            "[Auto-injected skill definitions. The full workflow is already in context; "
            "apply it directly and do not re-load it with load_skill_definition.]"
        ]
        for definition in selected:
            body = str(definition.body or "").strip() or str(definition.description or "")
            blocks.append("## Skill: %s (%s)\n\n%s" % (definition.title, definition.slug, body))
        return "\n\n".join(blocks)

    def _usage_hint(self, definition: SkillDefinition) -> str:
        """Extract a compact usage hint from skill sections or body text."""
        explicit_hint = str(getattr(definition, "usage_hint", "") or "").strip()
        if explicit_hint:
            lines = []
            for raw_line in explicit_hint.splitlines():
                line = raw_line.strip().lstrip("-0123456789. ")
                if line:
                    lines.append(line)
            if lines:
                return " ".join(lines)
            return explicit_hint
        sections = dict(definition.sections or {})
        for key in ("When To Use", "Execution Steps", "Workflow", "Purpose"):
            text = str(sections.get(key) or "").strip()
            if text:
                for raw_line in text.splitlines():
                    line = raw_line.strip().lstrip("-0123456789. ")
                    if line:
                        return shorten(line, 180)
                return shorten(text, 180)
        for raw_line in str(definition.body or "").splitlines():
            line = raw_line.strip()
            if line and not line.startswith("#"):
                return shorten(line, 180)
        return ""
