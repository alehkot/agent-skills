#!/usr/bin/env python3
"""Regression tests for the bundle checker; Python stdlib and Git only."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import validate_public as validator


class MarkdownLinksTests(unittest.TestCase):
    def test_quoted_titles_and_angle_destinations(self) -> None:
        text = (
            '[One](one.md "A title") [Two](two.md \'Another title\')\n'
            '[Three](<three words.md> "Title") [Four](four.md#section)'
        )
        self.assertEqual(
            validator.markdown_links(text),
            ["one.md", "two.md", "three words.md", "four.md#section"],
        )

    def test_titles_can_contain_backticks_and_parentheses(self) -> None:
        text = (
            '[One](one.md "Use `one`") [Two](two.md "Use `two`")\n'
            '[Three](three.md "A \\`") [Four](four.md "A \\`")\n'
            '[Five](five.md "A (title)") [Six](six.md (Title))'
        )
        self.assertEqual(
            validator.markdown_links(text),
            ["one.md", "two.md", "three.md", "four.md", "five.md", "six.md"],
        )

    def test_title_separator_accepts_tabs_and_multiple_spaces(self) -> None:
        for separator in (" ", "   ", "\t", " \t "):
            with self.subTest(separator=separator):
                self.assertEqual(
                    validator.markdown_links(f'[One](one.md{separator}"Title")'),
                    ["one.md"],
                )

    def test_bare_destinations_with_parentheses(self) -> None:
        text = (
            '[One](guide(v2).md "Version 2") '
            r'[Two](guide\(v2\).md#notes) '
            '[Three](guide(v(2(1))).md) [Next](next.md)'
        )
        self.assertEqual(
            validator.markdown_links(text),
            ["guide(v2).md", "guide(v2).md#notes", "guide(v(2(1))).md", "next.md"],
        )

    def test_inline_link_labels_may_contain_escaped_brackets(self) -> None:
        text = (
            r'[Guide \[draft\]](guide.md#notes "Read notes") '
            r'[Trailing slash \\](path.md) '
            r'\[Example \[draft\]](fake.md) '
            r'`[Code \[draft\]](fiction.md)` '
            r'[Next](next.md)'
        )
        self.assertEqual(
            validator.markdown_links(text), ["guide.md#notes", "path.md", "next.md"]
        )

    def test_unbalanced_destination_is_not_a_link(self) -> None:
        text = r'[Unclosed](guide(v2.md) [Escaped close](guide.md\) [Next](next.md)'
        self.assertEqual(validator.markdown_links(text), ["next.md"])

    def test_escaped_opening_backtick_does_not_hide_live_link(self) -> None:
        self.assertEqual(
            validator.markdown_links(r'\` [Actual](actual.md) `'),
            ["actual.md"],
        )
        self.assertEqual(validator.markdown_links(r'`\` [Actual](actual.md)'), ["actual.md"])

    def test_same_line_triple_backticks_are_not_a_fence(self) -> None:
        text = '```[Example](missing.md)``` [Actual](actual.md)\n[Next](next.md)'
        self.assertEqual(validator.markdown_links(text), ["actual.md", "next.md"])

    def test_code_spans_do_not_hide_adjacent_live_links(self) -> None:
        text = '`[Example](missing.md)` [Actual](actual.md)'
        self.assertEqual(validator.markdown_links(text), ["actual.md"])

    def test_code_span_delimiters_must_have_equal_lengths(self) -> None:
        cases = {
            '``[Example](missing.md)`` [Actual](actual.md)': ["actual.md"],
            '``a ` [Example](missing.md)``': [],
            '`a `` [Example](missing.md)`': [],
            '``unclosed [Actual](actual.md)`': ["actual.md"],
            '`unclosed [Actual](actual.md)``': ["actual.md"],
        }
        for text, expected in cases.items():
            with self.subTest(text=text):
                self.assertEqual(validator.markdown_links(text), expected)

    def test_backtick_and_tilde_fences_are_examples(self) -> None:
        for marker in ("```", "~~~~"):
            with self.subTest(marker=marker):
                text = (
                    f'{marker}markdown\n[Example](missing.md)\n{marker}\n'
                    '[Actual](actual.md)'
                )
                self.assertEqual(validator.markdown_links(text), ["actual.md"])

    def test_comment_blocks_and_fences_do_not_open_inside_each_other(self) -> None:
        text = (
            '   <!-- [Hidden](hidden.md) --> [Still raw HTML](also-hidden.md)\n'
            '<!--\n```markdown\n[Hidden](hidden.md)\n-->\n'
            '[Actual](actual.md)\n'
            '```markdown\n<!--\n```\n'
            '[After fence](after.md)\n'
            '<!-- unclosed\n[Hidden until EOF](hidden.md)\n'
        )
        self.assertEqual(validator.markdown_links(text), ["actual.md", "after.md"])

    def test_shorter_or_different_fence_does_not_end_example(self) -> None:
        text = (
            '````markdown\n```\n[Example](missing.md)\n~~~\n'
            '[Also example](missing.md)\n````\n[Actual](actual.md)'
        )
        self.assertEqual(validator.markdown_links(text), ["actual.md"])


class LinkValidationTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.files = {
            "README.md": "# Bundle\n## Local\n",
            "skills/example/SKILL.md": (
                '# Example\n[Guide](references/guide.md "Read the guide")\n'
                '[Space](<references/with space.md>)\n'
            ),
            "skills/example/references/guide.md": (
                '# Guide\n## Real heading\n## Real heading\n## Café\n'
                '```md\n## Not a heading\n```\n'
            ),
            "skills/example/references/with space.md": "# Space\n",
            "skills/other/SKILL.md": "# Other\n",
        }
        for name, content in self.files.items():
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
        self.addCleanup(patch.stopall)
        patch.object(validator, "ROOT", self.root).start()
        patch.object(validator, "PUBLIC_FILES", frozenset(self.files)).start()
        self.skill = "skills/example/SKILL.md"

    def test_titled_untracked_dependency_is_rejected(self) -> None:
        (self.root / "skills/example/references/extra.md").write_text("# Extra\n")
        for destination in (
            'references/extra.md "Extra"',
            "references/extra.md 'Extra'",
            '<references/extra.md> "Extra"',
            "references/extra.md",
        ):
            with self.subTest(destination=destination):
                with self.assertRaisesRegex(ValueError, "not in the bundle"):
                    validator.check_links(self.skill, f"[Extra]({destination})")

    def test_readme_titled_untracked_dependency_is_rejected(self) -> None:
        (self.root / "extra.md").write_text("# Extra\n")
        with self.assertRaisesRegex(ValueError, "not in the bundle"):
            validator.check_links("README.md", '[Extra](extra.md "Extra")')

    def test_readme_cross_file_fragment_is_checked(self) -> None:
        with self.assertRaisesRegex(ValueError, "incorrect anchor"):
            validator.check_links(
                "README.md", "[Guide](skills/example/references/guide.md#missing)"
            )

    def test_readme_same_file_fragment_is_checked(self) -> None:
        validator.check_links("README.md", "[Here](#local)")
        with self.assertRaisesRegex(ValueError, "incorrect anchor"):
            validator.check_links("README.md", "[Missing](#missing)")

    def test_supported_fragments_and_percent_decoding(self) -> None:
        for fragment in ("real-heading", "real-heading-1", "caf%C3%A9"):
            with self.subTest(fragment=fragment):
                validator.check_links(
                    "README.md",
                    f'[Guide](skills/example/references/guide.md#{fragment} "Guide")',
                )
        validator.check_links(self.skill, "[Space](references/with%20space.md)")
        validator.check_links(self.skill, '[Space](<references/with space.md> "Space")')

    def test_fenced_heading_is_not_a_valid_fragment(self) -> None:
        with self.assertRaisesRegex(ValueError, "incorrect anchor"):
            validator.check_links(
                self.skill, "[Example](references/guide.md#not-a-heading)"
            )

    def test_live_broken_link_next_to_code_is_rejected(self) -> None:
        for code in (
            '`[Example](fiction.md)`',
            '``[Example](fiction.md)``',
            '```md\n[Example](fiction.md)\n```\n',
            '~~~md\n[Example](fiction.md)\n~~~\n',
        ):
            with self.subTest(code=code):
                validator.check_links("README.md", code)
                with self.assertRaisesRegex(ValueError, "not in the bundle"):
                    validator.check_links("README.md", code + " [Live](missing.md)")

    def test_standalone_skill_boundary_remains_enforced(self) -> None:
        for destination in (
            '../other/SKILL.md "Other"',
            '../%6Fther/SKILL.md "Other"',
            '../../README.md "Bundle"',
        ):
            with self.subTest(destination=destination):
                with self.assertRaises(ValueError):
                    validator.check_links(self.skill, f"[Outside]({destination})")

    def test_bundle_escape_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            validator.check_links("README.md", '[Outside](../outside.md "Outside")')

    def test_allowlisted_but_missing_file_is_rejected(self) -> None:
        (self.root / "skills/example/references/guide.md").unlink()
        with self.assertRaises(ValueError):
            validator.check_links(self.skill, "[Guide](references/guide.md)")

    def test_parenthesized_destination_uses_existing_bundle_and_anchor_rules(self) -> None:
        name = "skills/example/references/guide(v2).md"
        (self.root / name).write_text("# Notes\n", encoding="utf-8")
        for destination in ("references/guide(v2).md", r"references/guide\(v2\).md"):
            with self.subTest(destination=destination):
                with self.assertRaisesRegex(ValueError, "not in the bundle"):
                    validator.check_links(self.skill, f"[Guide]({destination})")
                with patch.object(validator, "PUBLIC_FILES", validator.PUBLIC_FILES | {name}):
                    validator.check_links(self.skill, f'[Guide]({destination}#notes "Read notes")')
                    with self.assertRaisesRegex(ValueError, "incorrect anchor"):
                        validator.check_links(self.skill, f"[Guide]({destination}#missing)")

    def test_escaped_link_label_uses_existing_bundle_and_reference_rules(self) -> None:
        body = (
            r'[Guide \[draft\]](references/guide.md#real-heading)' + '\n'
            + '[Space](<references/with space.md>)\n'
        )
        self.skill_with_metadata(body)
        validator.validate_reference_resources(self.root / "skills/example")
        with self.assertRaisesRegex(ValueError, "not in the bundle"):
            validator.check_links(
                self.skill, r'[Guide \[draft\]](references/missing.md)'
            )
        with self.assertRaisesRegex(ValueError, "incorrect anchor"):
            validator.check_links(
                self.skill, r'[Guide \[draft\]](references/guide.md#missing)'
            )

    def test_external_destinations_are_not_local_dependencies(self) -> None:
        for destination in (
            "https://example.org/missing.md#missing",
            "//example.org/missing.md",
            "mailto:person@example.org",
        ):
            with self.subTest(destination=destination):
                validator.check_links("README.md", f'[External]({destination} "Title")')

    def test_reference_validation_uses_the_same_bundle_policy(self) -> None:
        validator.validate_reference_resources(self.root / "skills/example")
        extra = self.root / "skills/example/references/extra.md"
        extra.write_text("# Extra\n")
        with (self.root / self.skill).open("a") as stream:
            stream.write('\n[Extra](references/extra.md "Extra")\n')
        with self.assertRaisesRegex(ValueError, "not in the bundle"):
            validator.validate_reference_resources(self.root / "skills/example")

    def skill_with_metadata(self, body: str, comments: str = "") -> str:
        text = (
            '---\nname: example\ndescription: "Explain a concrete example."\n'
            + comments + '---\n' + body
        )
        validator.parse_skill_frontmatter("example", text)
        (self.root / self.skill).write_text(text, encoding="utf-8")
        return text

    def test_frontmatter_link_is_not_a_direct_reference(self) -> None:
        text = self.skill_with_metadata(
            '# Example\n[Space](<references/with space.md>)\n',
            '# [Guide](references/guide.md)\n',
        )
        validator.check_links(self.skill, text)
        with self.assertRaisesRegex(ValueError, "never linked directly"):
            validator.validate_reference_resources(self.root / "skills/example")

    def test_frontmatter_links_are_not_live_markdown(self) -> None:
        body = self.files[self.skill]
        for metadata in (
            '# [Unused](missing.md)\n',
            '# [Outside](../../README.md)\n',
        ):
            with self.subTest(metadata=metadata):
                text = self.skill_with_metadata(body, metadata)
                validator.check_links(self.skill, text)
                validator.validate_reference_resources(self.root / "skills/example")
        text = self.skill_with_metadata(body).replace(
            '"Explain a concrete example."',
            '"> Use [metadata](missing.md), not a Markdown body link."',
        )
        validator.parse_skill_frontmatter("example", text)
        (self.root / self.skill).write_text(text, encoding="utf-8")
        validator.check_links(self.skill, text)
        validator.validate_reference_resources(self.root / "skills/example")

    def test_frontmatter_fence_cannot_hide_body_links(self) -> None:
        text = self.skill_with_metadata(self.files[self.skill]).replace(
            'description: "Explain a concrete example."',
            'description: >-\n  ```markdown',
        )
        validator.parse_skill_frontmatter("example", text)
        (self.root / self.skill).write_text(text, encoding="utf-8")
        validator.validate_reference_resources(self.root / "skills/example")
        with self.assertRaisesRegex(ValueError, "not in the bundle"):
            validator.check_links(self.skill, text + "[Bad](missing.md)\n")

    def test_frontmatter_mask_preserves_body_line_numbers(self) -> None:
        text = self.skill_with_metadata('# Example\n## Details\n', '# Comment\n')
        body = validator.markdown_body(self.root / self.skill, text)
        self.assertEqual(len(body.splitlines()), len(text.splitlines()))
        self.assertEqual(
            [(number, title) for number, _, title, _ in validator.markdown_headings(body)],
            [(6, "Example"), (7, "Details")],
        )

    def test_frontmatter_mask_does_not_repair_missing_delimiters(self) -> None:
        for text in (
            '# Example\n',
            '---\nname: example\n# Still inside an unclosed header\n',
            '',
        ):
            with self.subTest(text=text):
                self.assertEqual(validator.markdown_body(Path(self.skill), text), text)
                with self.assertRaisesRegex(ValueError, "missing YAML frontmatter"):
                    validator.parse_skill_frontmatter("example", text)

    def test_frontmatter_comment_cannot_supply_a_fragment(self) -> None:
        self.skill_with_metadata('# Example\n', '# Hidden section\n')
        for source, target in (
            (self.skill, "#hidden-section"),
            ("README.md", "skills/example/SKILL.md#hidden-section"),
        ):
            with self.subTest(source=source):
                with self.assertRaisesRegex(ValueError, "incorrect anchor"):
                    validator.check_links(source, f"[Jump]({target})")

    def test_frontmatter_heading_does_not_change_body_anchor_numbering(self) -> None:
        self.skill_with_metadata(
            '# Example\n## Details\n## Details\n', '# Details\n'
        )
        for fragment in ("example", "details", "details-1"):
            validator.check_links(self.skill, f"[Jump](#{fragment})")
        with self.assertRaisesRegex(ValueError, "incorrect anchor"):
            validator.check_links(self.skill, "[Jump](#details-2)")

    def test_body_links_remain_live_after_frontmatter(self) -> None:
        for destination in ("missing.md", "../../README.md", "#missing"):
            with self.subTest(destination=destination):
                text = self.skill_with_metadata(f"# Example\n[Bad]({destination})\n")
                with self.assertRaises(ValueError):
                    validator.check_links(self.skill, text)

    def test_readme_horizontal_rules_do_not_hide_markdown(self) -> None:
        text = '---\n# Visible\n[Broken](missing.md)\n---\n'
        (self.root / "README.md").write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "not in the bundle"):
            validator.check_links("README.md", text)
        validator.check_links("README.md", "[Jump](#visible)")

    def test_code_example_does_not_count_as_direct_reference(self) -> None:
        (self.root / self.skill).write_text(
            '# Example\n`[Guide](references/guide.md)`\n'
            '[Space](<references/with space.md>)\n'
        )
        with self.assertRaisesRegex(ValueError, "never linked directly"):
            validator.validate_reference_resources(self.root / "skills/example")

    def test_commented_out_link_does_not_count_as_a_direct_reference(self) -> None:
        body = (
            '# Example\n<!-- [Guide](references/guide.md) -->\n'
            '[Space](<references/with space.md>)\n'
        )
        self.skill_with_metadata(body)
        skill_dir = self.root / "skills/example"
        with self.assertRaisesRegex(ValueError, "never linked directly"):
            validator.validate_reference_resources(skill_dir)
        self.skill_with_metadata(body + '[Guide](references/guide.md)\n')
        validator.validate_reference_resources(skill_dir)

    def test_comment_block_heading_does_not_supply_or_renumber_anchors(self) -> None:
        self.skill_with_metadata(
            '<!--\n## Hidden\n## Details\n-->\n## Details\n'
        )
        validator.check_links(self.skill, "[Jump](#details)")
        for fragment in ("hidden", "details-1"):
            with self.subTest(fragment=fragment):
                with self.assertRaisesRegex(ValueError, "incorrect anchor"):
                    validator.check_links(self.skill, f"[Jump](#{fragment})")

    def test_reference_fragment_is_checked(self) -> None:
        guide = self.root / "skills/example/references/guide.md"
        with guide.open("a", encoding="utf-8") as stream:
            stream.write('\n[Missing](#missing "Section")\n')
        with self.assertRaisesRegex(ValueError, "incorrect anchor"):
            validator.validate_reference_resources(self.root / "skills/example")

    def test_long_reference_still_requires_complete_contents(self) -> None:
        guide = self.root / "skills/example/references/guide.md"
        text = '# Guide\n\n## Details\n' + 'Explanation.\n' * 100
        guide.write_text(text, encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "need a Contents section"):
            validator.validate_reference_resources(self.root / "skills/example")
        guide.write_text(
            '# Guide\n\n## Contents\n\n[Details](#details "Read details")\n\n'
            '## Details\n' + 'Explanation.\n' * 100,
            encoding="utf-8",
        )
        validator.validate_reference_resources(self.root / "skills/example")



class InterfaceMetadataTests(unittest.TestCase):
    """Exercise metadata through check_skill, including its file-reading path."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.skill = self.root / "skills/handoff"
        (self.skill / "agents").mkdir(parents=True)
        (self.skill / "SKILL.md").write_text(
            "---\nname: handoff\ndescription: \"Prepare a continuation prompt.\"\n---\n",
            encoding="utf-8",
        )
        self.metadata = self.skill / "agents/openai.yaml"
        self.fields = {
            "display_name": "Handoff",
            "short_description": "Continue with fresh context",
            "default_prompt": "Use $handoff to continue.",
        }
        patcher = patch.object(validator, "ROOT", self.root)
        patcher.start()
        self.addCleanup(patcher.stop)

    def document(self, **overrides: str) -> str:
        fields = self.fields | overrides
        return "interface:\n" + "".join(
            f"  {key}: {json.dumps(value, ensure_ascii=False)}\n"
            for key, value in fields.items()
        )

    def check(self, text: str) -> None:
        self.metadata.write_text(text, encoding="utf-8")
        validator.check_skill("handoff")

    def test_canonical_interface_passes(self) -> None:
        self.check(self.document())

    def test_all_published_interfaces_pass(self) -> None:
        source = Path(__file__).resolve().parents[1]
        for name in validator.REFERENCES:
            with self.subTest(skill=name), patch.object(validator, "ROOT", source):
                validator.check_skill(name)

    def test_missing_wrong_or_duplicate_root_fails(self) -> None:
        text = self.document()
        for mutant in (
            text.removeprefix("interface:\n"),
            text.replace("interface:", "other:"),
            "interface: {}\n" + text.removeprefix("interface:\n"),
            text + "interface:\n",
            " interface:\n" + text.removeprefix("interface:\n"),
            "---\n" + text,
            text + "...\n",
        ):
            with self.subTest(text=mutant), self.assertRaises(ValueError):
                self.check(mutant)

    def test_duplicate_fields_fail_even_when_values_agree(self) -> None:
        for key, value in self.fields.items():
            for duplicate in (value, "Unrelated text"):
                with self.subTest(key=key, value=duplicate), self.assertRaises(ValueError):
                    self.check(self.document() + f"  {key}: {json.dumps(duplicate)}\n")

    def test_missing_fields_fail(self) -> None:
        for key in self.fields:
            text = "\n".join(
                line for line in self.document().splitlines()
                if not line.startswith(f"  {key}:")
            )
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.check(text)

    def test_unknown_fields_and_nested_blocks_fail(self) -> None:
        for extra in (
            '  unexpected: "Value"\n',
            'policy:\n  default_prompt: "Use $handoff"\n',
            '  nested:\n    default_prompt: "Use $handoff"\n',
        ):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                self.check(self.document() + extra)

    def test_wrong_field_token_does_not_satisfy_default_prompt(self) -> None:
        for key in ("display_name", "short_description"):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "default prompt"):
                self.check(self.document(**{key: "$handoff", "default_prompt": "Continue."}))

    def test_comment_token_does_not_satisfy_default_prompt(self) -> None:
        with self.assertRaisesRegex(ValueError, "default prompt"):
            self.check(self.document(default_prompt="Continue.") + "# Use $handoff\n")

    def test_longer_skill_name_or_embedded_token_fails(self) -> None:
        for token in ("$handoff-other", "$handoff2", "$handoff_other", "x$handoff", "$$handoff"):
            with self.subTest(token=token), self.assertRaisesRegex(ValueError, "default prompt"):
                self.check(self.document(default_prompt=f"Use {token}."))

    def test_exact_skill_token_with_punctuation_passes(self) -> None:
        for token in ("$handoff", "($handoff)", "`$handoff`", '"$handoff"', "$handoff."):
            with self.subTest(token=token):
                self.check(self.document(default_prompt=token))

    def test_escaped_quotes_backslashes_and_unicode_pass(self) -> None:
        self.check(self.document(display_name='Handoff "notes" \\ café 🔎'))
        # The check uses the decoded value, not its source spelling.
        self.check(self.document().replace("$handoff", r"\u0024handoff"))

    def test_invalid_escapes_quotes_and_trailing_data_fail(self) -> None:
        for value in (r'"Bad\q"', '"Unclosed', '"One" "Two"', '"Bad "quotes""', 'true', 'null', '["text"]'):
            text = self.document().replace('"Handoff"', value)
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.check(text)

    def test_empty_whitespace_controls_and_lone_surrogates_fail(self) -> None:
        for key in self.fields:
            for value in ("", "   ", "\t", "Text\nLine", "Text\x00", "Text\x7f", "Text\ud800"):
                fields = self.fields | {key: value}
                text = "interface:\n" + "".join(
                    f"  {k}: {json.dumps(v)}\n" for k, v in fields.items()
                )
                with self.subTest(key=key, value=repr(value)), self.assertRaises(ValueError):
                    self.check(text)

    def test_raw_controls_cannot_hide_in_comments_or_line_breaks(self) -> None:
        for text in (
            self.document() + "# ignored\x00comment\n",
            self.document(display_name="Not YAML-printable \ufffe"),
            self.document() + "# ignored\uffffcomment\n",
            self.document() + "# ignored\u2028fragment\n",
            self.document() + "# ignored\u2029fragment\n",
            self.document().replace("interface:\n", "interface:\x0c"),
        ):
            with self.subTest(text=repr(text)), self.assertRaises(ValueError):
                self.check(text)

    def test_field_order_comments_and_blank_lines_pass(self) -> None:
        self.check(
            "# metadata\n\ninterface:\n\n  # prompt first\n"
            + "".join(
                f"  {key}: {json.dumps(value)}\n"
                for key, value in reversed(list(self.fields.items()))
            )
            + "\n# end\n"
        )

    def test_non_yaml_whitespace_is_not_ignored_as_blank_or_comment(self) -> None:
        for prefix in ("\u00a0# comment\n", "\u00a0\n", "\u3000# comment\n"):
            with self.subTest(prefix=repr(prefix)), self.assertRaises(ValueError):
                self.check(prefix + self.document())

    def test_unsupported_indentation_or_single_quotes_fail(self) -> None:
        for text in (
            self.document().replace("  display_name:", "    display_name:"),
            self.document().replace("  display_name:", "\tdisplay_name:"),
            self.document().replace('"Handoff"', "'Handoff'"),
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.check(text)


class FrontmatterTests(unittest.TestCase):
    def document(self, description: str = '"A continuation prompt."') -> str:
        return f"---\nname: handoff\ndescription: {description}\n---\n# Handoff\n"

    def check(self, text: str) -> str:
        return validator.parse_skill_frontmatter("handoff", text)

    def test_all_published_frontmatter_is_supported(self) -> None:
        for name in validator.REFERENCES:
            with self.subTest(skill=name):
                text = (validator.ROOT / "skills" / name / "SKILL.md").read_text()
                self.assertTrue(validator.parse_skill_frontmatter(name, text))

    def test_json_strings_decode_quotes_backslashes_and_unicode(self) -> None:
        for value in ('Use "quoted" text and \\paths.', "Café 😀", "# literal: text"):
            with self.subTest(value=value):
                self.assertEqual(self.check(self.document(json.dumps(value))), value)

    def test_folded_paragraph_decodes_like_yaml(self) -> None:
        self.assertEqual(
            self.check(self.document(">-\n  First line.\n  Second line.\n  # Literal content.")),
            "First line. Second line. # Literal content.",
        )

    def test_fields_can_be_reordered_with_outside_comments_and_blank_lines(self) -> None:
        self.assertEqual(self.check(
            '---\n# Before\ndescription: >-\n  A prompt.\n\n# Between\n'
            'name: handoff\n# After\n\n---\n'
        ), "A prompt.")

    def test_decoded_description_length_boundaries(self) -> None:
        for length in (1, 1024):
            for scalar in (json.dumps("é" * length), ">-\n  " + "é" * length):
                with self.subTest(length=length, scalar=scalar):
                    self.assertEqual(len(self.check(self.document(scalar))), length)
        for scalar in (json.dumps("x" * 1025), ">-\n  " + "x" * 512 + "\n  " + "x" * 512):
            with self.subTest(scalar=scalar), self.assertRaisesRegex(ValueError, "1-1024"):
                self.check(self.document(scalar))

    def test_empty_and_whitespace_descriptions_fail(self) -> None:
        for scalar in ('""', '"   "', '"\\u00a0"', ">-", ">-\n  "):
            with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                self.check(self.document(scalar))

    def test_unsupported_scalar_styles_and_types_fail(self) -> None:
        for scalar in ("null", "true", "123", "[a, b]", "{a: b}", "'text'",
                       "plain text", "# comment", "|\n  text", ">\n  text",
                       "&anchor text", "*alias", "!!str text"):
            with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                self.check(self.document(scalar))

    def test_malformed_json_and_trailing_yaml_fail(self) -> None:
        for scalar in ('"unterminated', '"bad\\q"', '"ok" trailing', '"ok" # comment'):
            with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                self.check(self.document(scalar))

    def test_duplicate_unknown_quoted_and_stray_header_lines_fail(self) -> None:
        for extra in ('name: handoff', 'description: "Other"', '"name": other',
                      "'description': override", 'extra: value', '"extra": value',
                      'garbage', '  nested: value', '---oops'):
            text = self.document().replace('\n---\n#', f'\n{extra}\n---\n#')
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                self.check(text)

    def test_missing_fields_and_wrong_name_fail(self) -> None:
        for text in (self.document().replace('name: handoff\n', ''),
                     self.document().replace('description: "A continuation prompt."\n', ''),
                     self.document().replace('name: handoff', 'name: other'),
                     self.document().replace('name: handoff', 'name: "handoff"')):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.check(text)

    def test_invalid_delimiters_fail(self) -> None:
        for text in (self.document().replace('---', '----', 1),
                     self.document().replace('\n---\n', '\n---tail\n'),
                     self.document().replace('\n---\n', '\n'),
                     'prefix\n' + self.document()):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.check(text)

    def test_ambiguous_folded_indentation_or_multiple_paragraphs_fail(self) -> None:
        for scalar in ('>-\n text', '>-\n   text', '>-\n\ttext',
                       '>-\n  first\n\n  second', '>-\n  first\n# comment\n  second',
                       '>-\n  first\n\n  # hidden continuation',
                       '>-\n  first\n\n  # ' + 'x' * 1025):
            with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                self.check(self.document(scalar))

    def test_indented_comment_after_blank_cannot_bypass_description_limit(self) -> None:
        for separator in ("", " ", "  "):
            for indent in ("  ", "   ", "    "):
                for content in ("# second", "# " + "x" * 1025):
                    scalar = f">-\n  first\n{separator}\n{indent}{content}"
                    with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                        self.check(self.document(scalar))

    def test_raw_and_decoded_controls_cannot_create_field_boundaries(self) -> None:
        for char in ('\t', '\x00', '\x85', '\u2028', '\u2029', '\ud800', '\ufffe', '\uffff'):
            for scalar in ('"before' + char + 'after"', json.dumps('before' + char + 'after')):
                with self.subTest(scalar=scalar), self.assertRaises(ValueError):
                    self.check(self.document(scalar))

    def test_markdown_body_is_not_parsed_as_frontmatter(self) -> None:
        self.assertEqual(self.check(self.document() + '\n---\n"name": other\n'),
                         "A continuation prompt.")


class BundleIntegrationTests(unittest.TestCase):
    """Exercise the command on real tracked files in an isolated checkout."""

    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        source = Path(__file__).resolve().parents[1]
        for name in validator.PUBLIC_FILES:
            target = self.root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, target)
        # Copy the tested implementation, including when testing an older baseline.
        shutil.copyfile(validator.__file__, self.root / "scripts/validate_public.py")
        self.git("init", "-q")
        self.git("add", ".")

    def git(self, *args: str) -> None:
        subprocess.run(
            ["git", "-C", str(self.root), *args],
            check=True, capture_output=True, text=True, timeout=10,
        )

    def validate(self) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(self.root / "scripts/validate_public.py")],
            cwd=self.root, capture_output=True, text=True, timeout=10,
        )

    def append(self, name: str, text: str) -> None:
        with (self.root / name).open("a", encoding="utf-8") as stream:
            stream.write("\n" + text + "\n")

    def test_clean_checkout_passes(self) -> None:
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(f"Validated {len(validator.REFERENCES)} skills", result.stdout)

    def replace_frontmatter(self, header: str) -> None:
        path = self.root / "skills/handoff/SKILL.md"
        text = path.read_text(encoding="utf-8")
        body = text.split("\n---\n", 1)[1]
        path.write_text("---\n" + header + "\n---\n" + body, encoding="utf-8")

    def test_empty_quoted_description_fails_cli(self) -> None:
        self.replace_frontmatter('name: handoff\ndescription: ""')
        self.assertNotEqual(self.validate().returncode, 0)

    def test_malformed_description_fails_cli(self) -> None:
        self.replace_frontmatter('name: handoff\ndescription: "unterminated')
        self.assertNotEqual(self.validate().returncode, 0)

    def test_quoted_duplicate_name_fails_cli(self) -> None:
        self.replace_frontmatter('name: handoff\ndescription: "A prompt."\n"name": other')
        self.assertNotEqual(self.validate().returncode, 0)

    def test_oversized_description_fails_cli(self) -> None:
        self.replace_frontmatter('name: handoff\ndescription: ' + json.dumps("x" * 1025))
        self.assertNotEqual(self.validate().returncode, 0)

    def test_json_quoted_description_passes_cli(self) -> None:
        self.replace_frontmatter('name: handoff\ndescription: "A continuation prompt."')
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_standalone_skill_copies_retain_license(self) -> None:
        expected = (self.root / "LICENSE").read_bytes()
        with tempfile.TemporaryDirectory() as destination:
            for name in validator.REFERENCES:
                with self.subTest(skill=name):
                    installed = Path(destination) / name
                    shutil.copytree(self.root / "skills" / name, installed)
                    self.assertTrue((installed / "SKILL.md").is_file())
                    self.assertEqual((installed / "LICENSE").read_bytes(), expected)
            self.assertFalse((Path(destination) / "LICENSE").exists())

    def test_changed_or_empty_skill_license_fails(self) -> None:
        expected = (self.root / "LICENSE").read_bytes()
        for name in validator.REFERENCES:
            path = self.root / "skills" / name / "LICENSE"
            for content in (b"MIT License\n", b""):
                with self.subTest(skill=name, content=content):
                    path.write_bytes(content)
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertIn(f"skills/{name}/LICENSE", result.stderr)
                    self.assertIn("must match repository LICENSE", result.stderr)
            path.write_bytes(expected)

    def test_missing_skill_license_fails(self) -> None:
        expected = (self.root / "LICENSE").read_bytes()
        for name in validator.REFERENCES:
            with self.subTest(skill=name):
                path = self.root / "skills" / name / "LICENSE"
                path.unlink()
                result = self.validate()
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn(f"skills/{name}/LICENSE", result.stderr)
                path.write_bytes(expected)

    def test_skill_license_must_be_tracked(self) -> None:
        for name in validator.REFERENCES:
            with self.subTest(skill=name):
                path = f"skills/{name}/LICENSE"
                self.git("rm", "--cached", path)
                result = self.validate()
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn("Tracked inventory differs", result.stderr)
                self.assertIn(path, result.stderr)
                self.git("add", path)

    def test_root_license_update_requires_resynchronizing_copies(self) -> None:
        path = self.root / "LICENSE"
        updated = path.read_bytes() + b"\n"
        path.write_bytes(updated)
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("must match repository LICENSE", result.stderr)
        for name in validator.REFERENCES:
            (self.root / "skills" / name / "LICENSE").write_bytes(updated)
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_behavioral_fixtures_stay_out_of_public_bundle(self) -> None:
        self.assertFalse(any(p.startswith("evals/") for p in validator.PUBLIC_FILES))
        path = "evals/private.md"
        (self.root / "evals").mkdir()
        (self.root / path).write_text("Private fixture\n", encoding="utf-8")
        self.git("check-ignore", "-q", path)
        self.git("add", "-f", path)
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Tracked inventory differs", result.stderr)
        self.assertIn(path, result.stderr)

    def test_skill_references_must_be_in_tracked_bundle(self) -> None:
        for name, references in validator.REFERENCES.items():
            for reference in references:
                with self.subTest(skill=name, reference=reference):
                    path = f"skills/{name}/references/{reference}"
                    self.git("rm", "--cached", path)
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertIn("Tracked inventory differs", result.stderr)
                    self.assertIn(path, result.stderr)
                    self.git("add", path)

    def test_skill_references_require_direct_entrypoint_link(self) -> None:
        for name, references in validator.REFERENCES.items():
            path = self.root / "skills" / name / "SKILL.md"
            original = path.read_text(encoding="utf-8")
            for reference in references:
                with self.subTest(skill=name, reference=reference):
                    path.write_text(
                        original.replace(
                            f"[{reference}](references/{reference})", reference,
                        ),
                        encoding="utf-8",
                    )
                    result = self.validate()
                    self.assertNotEqual(result.returncode, 0, result.stdout)
                    self.assertIn("never linked directly", result.stderr)
            path.write_text(original, encoding="utf-8")

    def test_titled_untracked_runtime_reference_fails(self) -> None:
        extra = self.root / "skills/handoff/references/extra.md"
        extra.write_text("# Extra\n", encoding="utf-8")
        self.append("skills/handoff/SKILL.md", '[Extra](references/extra.md "Extra")')
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("not in the bundle", result.stderr)

    def test_examples_pass_but_live_broken_link_fails(self) -> None:
        self.append(
            "README.md",
            '`[Example](not-a-real-file.md)`\n\n'
            '```markdown\n[Example](not-a-real-file.md)\n```',
        )
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.append("README.md", '[Live](not-a-real-file.md "Missing")')
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("not in the bundle", result.stderr)

    def test_readme_broken_fragment_fails(self) -> None:
        self.append("README.md", "[Handoff](skills/handoff/SKILL.md#does-not-exist)")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("incorrect anchor", result.stderr)

    def test_title_backticks_cannot_hide_missing_dependency(self) -> None:
        self.append(
            "README.md", r'[License](LICENSE "A \`") [Missing](missing.md "A \`")'
        )
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("not in the bundle", result.stderr)

    def test_same_line_triple_code_cannot_hide_missing_dependency(self) -> None:
        self.append("README.md", '```literal``` [Missing](missing.md)')
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("not in the bundle", result.stderr)

    def test_escaped_backtick_cannot_hide_missing_dependency(self) -> None:
        self.append("README.md", r'\` [Missing](missing.md) `')
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("not in the bundle", result.stderr)

    def test_tab_separated_valid_title_passes(self) -> None:
        self.append("README.md", '[License](LICENSE\t"License")')
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)


    def test_misleading_interface_metadata_fails_at_cli(self) -> None:
        path = self.root / "skills/handoff/agents/openai.yaml"
        original = path.read_text(encoding="utf-8")
        for mutant in (
            original.replace("interface:", "other:"),
            original + '  default_prompt: "Continue without a skill."\n',
            original.replace('"Handoff"', '"$handoff"').replace("Use $handoff to", "Continue to"),
            original.replace("$handoff", "$handoff-other"),
            original.replace('"Handoff"', r'"Invalid\q"'),
            original.replace('"Handoff"', '"   "'),
        ):
            with self.subTest(metadata=mutant):
                path.write_text(mutant, encoding="utf-8")
                result = self.validate()
                self.assertNotEqual(result.returncode, 0, result.stdout)
                self.assertIn("validation failed:", result.stderr)

    def test_escaped_interface_string_passes_at_cli(self) -> None:
        path = self.root / "skills/handoff/agents/openai.yaml"
        path.write_text(
            path.read_text(encoding="utf-8").replace('"Handoff"', r'"Handoff \"notes\""'),
            encoding="utf-8",
        )
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_unexpected_tracked_file_still_fails(self) -> None:
        (self.root / "extra.md").write_text("# Extra\n", encoding="utf-8")
        self.git("add", "-f", "extra.md")
        result = self.validate()
        self.assertNotEqual(result.returncode, 0, result.stdout)
        self.assertIn("Tracked inventory differs", result.stderr)


if __name__ == "__main__":
    unittest.main()
