"""Regression tests for publication gates, panel failures, and offline builders."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from common import HERE, book_config, load_config, merge, write_json
from lint_book import lint
from check_diagrams import check
from verify_book import aggregate, parse_panel, providers_from, run_panel, verify
from build_reader import build as build_reader, embed_images
from build_shelf import build as build_shelf


def panel(family, verdict="correct"):
    return dict(family=family, status="complete", claims=[dict(claim="Two plus two equals four", verdict=verdict, reasoning="Direct addition gives four", correct_value="4")])


class ToolchainTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        fragment = json.loads((HERE.parent.parent / ".agents/skills/write-book/references/forms/narrative.lint.json").read_text())
        self.cfg = merge(load_config(), fragment)
        self.cfg["depth_min"] = 20

    def tearDown(self):
        self.temp.cleanup()

    def chapter(self, text=None):
        path = self.root / "ch01-test.md"
        path.write_text(text or "# 測試\n\n" + "形成問題之前，人們習慣接受眼前的解釋。" * 5)
        return path

    def test_zero_chapters_fails(self):
        self.assertFalse(lint(self.root, self.cfg)["passed"])
        (self.root / "topic.md").write_text("# Topic\n" + "內容" * 200)
        self.assertEqual(lint(self.root, self.cfg)["chapter_count"], 0)

    def test_narrative_depth_and_code_exclusion(self):
        self.chapter()
        self.assertTrue(lint(self.root, self.cfg)["passed"])
        self.chapter("# 測試\n```\n" + "內容" * 100 + "\n```\n")
        self.assertFalse(lint(self.root, self.cfg)["passed"])

    def test_instructional_contract(self):
        self.chapter()
        cfg = load_config()
        cfg["depth_min"] = 20
        self.assertFalse(lint(self.root, cfg)["passed"])
        text = "# 測試\n" + "內容" * 30 + "\n"
        text += "\n".join("## " + slot[0] for slot in cfg["skeleton_slots"])
        text += "\n### 參考解答\n難度：入門，10 分鐘\n```\n2 + 2 = 4\n```\n"
        self.chapter(text)
        self.assertTrue(lint(self.root, cfg)["passed"])

    def test_local_config_is_automatically_loaded(self):
        write_json(self.root / "_meta/lint.config.json", self.cfg)
        self.assertEqual(book_config(self.root)["severity"]["skeleton"], "off")

    def test_invalid_config_fails(self):
        path = self.root / "bad.json"
        write_json(path, {"severity": {"depth": "pass"}})
        with self.assertRaises(ValueError):
            load_config(config=path)

    def test_metadata_is_not_a_chapter(self):
        path = self.root / "_meta/ch-not-a-chapter.md"
        path.parent.mkdir()
        path.write_text("test")
        self.assertEqual(lint(self.root, self.cfg)["chapter_count"], 0)

    def test_simplified_and_vocabulary_errors(self):
        self.chapter("# 測試\n" + "內容" * 30 + "\n这是軟件\n")
        self.assertFalse(lint(self.root, self.cfg)["passed"])
        self.chapter("# 測試\n" + "我們的內容" * 30 + "\n法布里修斯走了三公里，于先生與皇后。")
        self.assertTrue(lint(self.root, self.cfg)["passed"])

    def test_bold_flanking_errors(self):
        self.chapter("# 測試\n" + "內容" * 30 + "\n這是**「無法渲染的粗體」**與**大腦旋轉（mental rotation）**之中。\n")
        report = lint(self.root, self.cfg)
        self.assertFalse(report["passed"])
        rules = [f["rule"] for f in report["files"][0]["findings"]]
        self.assertIn("bold_flanking", rules)
        self.chapter("# 測試\n" + "內容" * 30 + "\n這是「**可以渲染的粗體**」與**大腦旋轉**（mental rotation）之中。\n")
        self.assertTrue(lint(self.root, self.cfg)["passed"])

    def test_diagram_widths_and_unclosed_fences(self):
        self.chapter("# 測試\n```text\n┌────┐\n│中文│\n└────┘\n```\n")
        self.assertTrue(check(self.root)["passed"])
        self.chapter("# 測試\n```text\n┌────┐\n│中文字│\n└────┘\n```\n")
        self.assertFalse(check(self.root)["passed"])
        self.chapter("# 測試\n```\nunclosed\n")
        self.assertFalse(check(self.root)["passed"])

    def test_invalid_or_empty_panels_do_not_vote(self):
        for value in ["garbage", '{"status":"complete","claims":[]}', '{"status":"complete","claims":[{"verdict":"correct"}]}']:
            with self.assertRaises(ValueError):
                parse_panel(value)

    def test_quorum_and_writer_exclusion(self):
        self.assertEqual(aggregate([panel("google"), panel("anthropic")], "openai"), "PASS")
        self.assertEqual(aggregate([panel("openai"), panel("google")], "openai"), "INCONCLUSIVE")
        self.assertEqual(aggregate([panel("google"), panel("google")], "openai"), "INCONCLUSIVE")
        self.assertEqual(aggregate([panel("google", "imprecise"), panel("anthropic")], "openai"), "WARN")
        self.assertEqual(aggregate([panel("google", "incorrect"), panel("anthropic", "incorrect")], "openai"), "FAIL")
        self.assertEqual(aggregate([panel("google"), panel("anthropic"), {"family": "openai", "status": "error"}], "openai"), "PASS")

    def test_duplicate_family_config_rejected(self):
        path = self.root / "panel.json"
        write_json(path, {"providers": [{"family": "google", "command": ["x"]}] * 2})
        with self.assertRaises(ValueError):
            providers_from(path)

    def test_cli_timeout_and_invalid_json(self):
        provider = dict(family="google", command=[sys.executable, "-c", "import time; time.sleep(10)"])
        self.assertEqual(run_panel(provider, "prompt", .1)["status"], "error")
        provider["command"] = [sys.executable, "-c", "print('not JSON')"]
        self.assertEqual(run_panel(provider, "prompt", 2)["status"], "error")

    def test_cache_invalidation_and_unmatched_selection(self):
        chapter = self.chapter()
        write_json(self.root / "_meta/dummy.json", {})
        baseline = self.root / "_meta/running-examples.md"
        baseline.write_text("No shared numbers")
        providers = [dict(family=f, command=["test"]) for f in ["google", "anthropic"]]
        with patch("verify_book.run_panel", side_effect=lambda p, *a: panel(p["family"])) as call:
            def run(**kw):
                return verify(self.root, self.cfg, providers, "openai", "Check claims", 1, **kw)
            self.assertEqual(run()["verdict"], "PASS")
            self.assertEqual(call.call_count, 2)
            run()
            self.assertEqual(call.call_count, 2)
            baseline.write_text("Changed baseline")
            run()
            self.assertEqual(call.call_count, 4)
            chapter.write_text(chapter.read_text() + "\nNew claim")
            run()
            self.assertEqual(call.call_count, 6)
            run(no_cache=True)
            self.assertEqual(call.call_count, 8)
            evidence = self.root / "_meta/source-evidence" / (chapter.stem + ".md")
            evidence.parent.mkdir()
            evidence.write_text("Independently read primary-source passage")
            run()
            self.assertEqual(call.call_count, 10)
            with self.assertRaises(ValueError):
                run(selected=["not-a-chapter"])

    def setup_reader(self):
        source = self.chapter("# 測試\n\n內容 </script><script>window.bad=true</script>")
        config = self.root / "book.config.json"
        write_json(config, dict(id="test", title="Test </script> ' \"", groups=[dict(title="章節", files=[source.name])], output="reader.html"))
        registry = self.root / "books.json"
        write_json(registry, dict(shelf_output="shelf.html", books=[dict(id="test", config=config.name)]))
        return config, registry

    def test_builders_and_script_escaping(self):
        config, registry = self.setup_reader()
        build_shelf(registry)
        build_reader(config, registry)
        text = (self.root / "reader.html").read_text()
        self.assertNotIn("@@BOOK_DATA@@", text)
        self.assertIn("\\u003c/script\\u003e", text)
        self.assertNotIn("window.bad=true</script>", text)
        self.assertIn('href="shelf.html"', text)
        self.assertIn("wrapCJK", text)

    def test_duplicate_manifest_and_missing_source_fail(self):
        config, registry = self.setup_reader()
        build_shelf(registry)
        cfg = json.loads(config.read_text())
        cfg["groups"][0]["files"] *= 2
        write_json(config, cfg)
        with self.assertRaises(ValueError):
            build_reader(config, registry)
        cfg["groups"][0]["files"] = ["missing.md"]
        write_json(config, cfg)
        with self.assertRaises(ValueError):
            build_shelf(registry)

    def test_duplicate_book_namespace_rejected(self):
        config, registry = self.setup_reader()
        data = json.loads(registry.read_text())
        data["books"] *= 2
        write_json(registry, data)
        with self.assertRaises(ValueError):
            build_shelf(registry)

    def test_empty_manifest_group_fails(self):
        config, registry = self.setup_reader()
        cfg = json.loads(config.read_text())
        cfg["groups"].append(dict(title="Missing", dir="absent", pattern="*.md"))
        write_json(config, cfg)
        with self.assertRaises(ValueError):
            build_shelf(registry)

    def test_image_embedding_and_remote_failure(self):
        source = self.chapter()
        (self.root / "test.png").write_bytes(b"test")
        self.assertIn("data:image/png;base64,", embed_images("![caption](test.png)", source))
        with self.assertRaises(ValueError):
            embed_images("![caption](https://example.com/test.png)", source)

    def test_plot_style_and_reader_figure_lightbox(self):
        from plot_style import PALETTE, apply_editorial_style, new_figure, save_figure

        apply_editorial_style()
        fig, ax = new_figure("測試標題", "測試副標題")
        ax.plot([0, 1, 2], [1, 2, 1.5], color=PALETTE["blue"])
        out_png = self.root / "chart.png"
        save_figure(fig, out_png)
        self.assertTrue(out_png.is_file() and out_png.stat().st_size > 1000)

        # Missing glyph must raise under strict_glyphs=True when a font lacks it
        fig2, ax2 = new_figure("測試缺字", "A \u21d2 B")
        ax2.plot([0, 1], [0, 1])
        bad_png = self.root / "bad.png"
        if apply_editorial_style() == "PingFang TC":
            with self.assertRaises(ValueError):
                save_figure(fig2, bad_png, strict_glyphs=True)
            self.assertFalse(bad_png.exists())
        else:
            save_figure(fig2, bad_png, strict_glyphs=False)

        # Built reader includes figure caption wrapper and lightbox overlay
        config, registry = self.setup_reader()
        build_shelf(registry)
        build_reader(config, registry)
        reader_html = (self.root / "reader.html").read_text()
        self.assertIn("figure.book-fig", reader_html)
        self.assertIn("openLightbox", reader_html)

    def test_lint_config_schema_validation(self):
        from common import load_config

        bad_vocab = self.root / "bad_vocab.json"
        write_json(bad_vocab, dict(vocab_error=[]))
        with self.assertRaises(ValueError) as ctx:
            load_config("zh-TW", bad_vocab)
        self.assertIn("vocab_error", str(ctx.exception))

        empty_vocab = self.root / "empty_vocab.json"
        write_json(empty_vocab, dict(vocab_error={}))
        cfg = load_config("zh-TW", empty_vocab)
        self.assertIn("默認", cfg["vocab_error"])

        bad_regex = self.root / "bad_regex.json"
        write_json(bad_regex, dict(vocab_regex_warn=[dict(pattern="[unclosed", term="x", replace="y")]))
        with self.assertRaises(ValueError):
            load_config("zh-TW", bad_regex)

        bad_bool = self.root / "bad_bool.json"
        write_json(bad_bool, dict(depth_min=True))
        with self.assertRaises(ValueError):
            load_config("zh-TW", bad_bool)

        # CLI returns valid failing JSON on bad config
        self.chapter()
        proc = subprocess.run(
            [sys.executable, str(HERE / "lint_book.py"), str(self.root), "--config", str(bad_vocab), "--json"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(proc.returncode, 1)
        data = json.loads(proc.stdout)
        self.assertFalse(data["passed"])
        self.assertTrue(any("vocab_error" in e for e in data["errors"]))

    def test_worked_example_blocks_and_katex_checks(self):
        cfg = load_config("zh-TW")
        cfg["severity"].update(skeleton="off", skeleton_order="off", solution="off", difficulty="off", time="off", worked_example="error")

        # Display math $$2+2=4$$ satisfies worked_example
        self.chapter(text="# 測試\n\n" + "測" * 2600 + "\n\n$$2+2=4$$\n\n售價 $100 與 US$20 不該誤報。")
        rep = lint(self.root, cfg, strict_math=True)
        self.assertTrue(rep["passed"], rep)
        self.assertEqual(rep["files"][0]["findings"], [])

        # Digits between two empty code fences must NOT satisfy worked_example
        self.chapter(text="# 測試\n\n" + "測" * 2600 + "\n\n```text\nalpha\n```\n正文數字 42\n```text\nbeta\n```\n")
        rep2 = lint(self.root, cfg)
        self.assertFalse(rep2["passed"])
        self.assertTrue(any(f["rule"] == "worked_example" for f in rep2["files"][0]["findings"]))

        # Unbalanced \( and single-$ math and strict KaTeX syntax error
        self.chapter(text="# 測試\n\n" + "測" * 2600 + "\n\n$$2+2=4$$\n\n壞掉的 \\(x + 1\n\n單錢號 $x^2 + 1$\n\n$$\\frac{1}{$$\n")
        rep3 = lint(self.root, cfg, strict_math=True)
        rules = {f["rule"] for f in rep3["files"][0]["findings"]}
        self.assertIn("math_syntax", rules)
        self.assertIn("single_dollar_math", rules)
        self.assertIn("math_katex", rules)

    def test_embed_images_hardening(self):
        source = self.chapter()
        (self.root / "local.png").write_bytes(b"pngbytes")
        # Remote image inside fenced code block must NOT fail
        md_code = "```markdown\n![demo](https://example.com/a.png)\n```\n\n![ok](local.png)\n"
        out = embed_images(md_code, source, allowed_root=self.root)
        self.assertIn("https://example.com/a.png", out)
        self.assertIn("data:image/png;base64,", out)
        # Reference-style and HTML <img> in prose must fail
        with self.assertRaises(ValueError):
            embed_images("![alt][ref]\n\n[ref]: https://example.com/x.png", source, allowed_root=self.root)
        with self.assertRaises(ValueError):
            embed_images('<img src="https://example.com/x.png">', source, allowed_root=self.root)
        # Path traversal outside allowed_root must fail
        sub = self.root / "book-src"
        sub.mkdir()
        ch = sub / "ch01.md"
        ch.write_text("hi")
        with self.assertRaises(ValueError):
            embed_images("![escape](../local.png)", ch, allowed_root=sub)

    def test_python_workflow_scripts_contract(self):
        import asyncio
        import re
        scripts_dir = HERE.parent.parent / ".agents/skills/write-book/scripts"

        def run_py_workflow(script_name, wf_args, agent_fn):
            code = (scripts_dir / script_name).read_text(encoding="utf-8")
            # Wrap top-level await script in an async function matching run_workflow semantics
            indented = "\n".join("    " + ln for ln in code.splitlines())
            wrapped = f"async def _wf_main():\n{indented}\n"
            buf = []
            ns = {
                "args": wf_args,
                "agent": agent_fn,
                "parallel": lambda items, fn: asyncio.gather(*(fn(it) for it in items)),
                "phase": lambda name: None,
                "log": lambda *a: None,
                "print": lambda *a, **kw: buf.append(" ".join(str(x) for x in a)),
            }
            exec(compile(wrapped, script_name, "exec"), ns)
            asyncio.run(ns["_wf_main"]())
            return json.loads("".join(buf))

        # 1. p2_write_chapters.py: retry + 1-to-1 output + maxAttempts validation
        calls = {}
        async def p2_agent(prompt, schema, role, type_name, workspace, model):
            calls[role] = calls.get(role, 0) + 1
            if role == "write:ch01#1":
                return None
            return dict(chapter_id="ch01", status="written", depth_units=3000, terms_defined=[], bridge_used="none", notes="ok")
        p2_out = run_py_workflow(
            "p2_write_chapters.py",
            dict(skillDir="/s", bookSrc="/b", lang="zh-TW", form="narrative", templatePath="/t", chapters=[dict(id="ch01", file="ch01.md", brief="b")], maxAttempts=2),
            p2_agent,
        )
        self.assertEqual(p2_out["written"], 1)
        self.assertEqual(p2_out["results"][0]["attempts"], 2)
        with self.assertRaises(ValueError):
            run_py_workflow(
                "p2_write_chapters.py",
                dict(skillDir="/s", bookSrc="/b", lang="zh-TW", form="narrative", templatePath="/t", chapters=[dict(id="ch01", file="ch01.md", brief="b")], maxAttempts=5),
                p2_agent,
            )

        # 2. p4_adjudicate.py: missing families quarantined, unconfirmed book_wrong quarantined, per-file fix serialization
        fix_events = []
        async def p4_agent(prompt, schema, role, type_name, workspace, model):
            if role.startswith("arbiter:"):
                if "AGREE" in prompt:
                    return dict(agrees_with_verifier=True, correct_value="42", confidence="high", reasoning="ok")
                return dict(agrees_with_verifier=False, correct_value="4", confidence="high", reasoning="disagree")
            if role.startswith("tiebreak:"):
                fam = re.search(r"family \((\w+)\)", prompt).group(1)
                if "UNCONFIRMED" in prompt:
                    return dict(ran=True, family=fam, verdict="book_wrong", confirmed_value="", detail="wrong")
                return dict(ran=True, family=fam, verdict="book_correct", confirmed_value="", detail="ok")
            fix_events.append(("start", role))
            await asyncio.sleep(0.01)
            fix_events.append(("end", role))
            return dict(edited=True, summary="fixed")

        p4_out = run_py_workflow(
            "p4_adjudicate.py",
            dict(
                skillDir="/s", bookSrc="/b", arbiterTemplate="/a", writerFamily="google", panelConfig="/custom/panel.json",
                findings=[
                    dict(file="ch01.md", claim="AGREE1", verifier_value="42", families=["openai"]),
                    dict(file="ch01.md", claim="AGREE2", verifier_value="42", families=["openai"]),
                    dict(file="ch02.md", claim="MISSING_FAM", verifier_value="5", families=[]),
                    dict(file="ch03.md", claim="UNCONFIRMED", verifier_value="5", families=["openai"]),
                    dict(file="ch04.md", claim="DISMISS", verifier_value="5", families=["openai"]),
                ],
            ),
            p4_agent,
        )
        outcomes = [r["outcome"] for r in p4_out["records"]]
        self.assertEqual(outcomes, ["fixed", "fixed", "quarantined", "quarantined", "dismissed"])
        # Same-file fixes must not overlap: start, end, start, end
        self.assertEqual([e[0] for e in fix_events], ["start", "end", "start", "end"])

        # 3. p4_5_teach_test.py: distinguishes error vs failed vs passed and defaults solver to flash_lite
        solver_models = []
        async def p45_agent(prompt, schema, role, type_name, workspace, model):
            if role.startswith("gen:"):
                return dict(problem="p", expected_approach="a", pass_criteria="c")
            if role.startswith("solve:"):
                solver_models.append(model)
                if role == "solve:ch02":
                    return None
                return dict(solution="s", used_chapter_method=True, stuck_points=[])
            return dict(passed=(role == "judge:ch01"), gaps=[] if role == "judge:ch01" else ["gap"], reason="r")

        p45_out = run_py_workflow(
            "p4_5_teach_test.py",
            dict(skillDir="/s", bookSrc="/b", templatePath="/t", chapters=[
                dict(id="ch01", file="ch01.md", goal="g1"),
                dict(id="ch02", file="ch02.md", goal="g2"),
                dict(id="ch03", file="ch03.md", goal="g3"),
            ]),
            p45_agent,
        )
        self.assertEqual(p45_out["solver_model"], "flash_lite")
        self.assertEqual(set(solver_models), {"flash_lite"})
        self.assertEqual([r["status"] for r in p45_out["results"]], ["passed", "error", "failed"])


if __name__ == "__main__":
    unittest.main()
