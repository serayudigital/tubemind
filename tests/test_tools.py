#!/usr/bin/env python3
"""TubeMind test suite: every tool, every skill, the pack itself.

Run: python tests/test_tools.py
No dependencies beyond the standard library.
"""
import json
import os
import re
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from helpers import REPO, read, run_json, run_tool, skill_dirs, write_temp

GOOD_DRAFT = """I Billed 4 Hours a Week for Formatting
Thumbnail: 4 HOURS A WEEK
Opening: This invoice is why I changed my prices, and the formatting line is the smallest problem on it.
0:00 The invoice that started it
I billed four hours a week for formatting. The clause nobody reads caused it, and I will show the template at the end.
2:00 The clause nobody reads
Clause four is where the file ownership goes. That is why the formatting kept coming back every single week.
4:00 The template, filled in live
Here is the result. The template cut the formatting to 20 minutes, and the answer is the clause, not the tool.
Watch next: the pricing video, linked in the description.
"""

DESCRIPTION = """The invoice template that ended four hours a week of formatting, and the clause that made it necessary.
Chapters:
0:00 The invoice that started it
1:12 The clause nobody reads
3:40 The template, filled in live
6:05 What I charge now
The template is linked in the description.
#freelance #invoicing #templates
"""


class TestHookscore(unittest.TestCase):
    def test_scores_a_good_title_higher_than_a_greeting(self):
        _, good = run_json("hookscore.py", "--hook",
                           "Stop opening with your channel intro")
        _, bad = run_json("hookscore.py", "--hook",
                          "Hey guys welcome back to the channel")
        self.assertGreater(good[0]["score"], bad[0]["score"])

    def test_greeting_is_a_dealbreaker(self):
        proc, out = run_json("hookscore.py", "--hook",
                             "Hey guys welcome back to the channel")
        self.assertTrue(out[0]["greeting_opener"])
        self.assertLessEqual(out[0]["score"], 25)
        self.assertEqual(proc.returncode, 1)

    def test_every_property_is_scored(self):
        _, out = run_json("hookscore.py", "--hook",
                          "I billed 4 hours a week for formatting")
        self.assertEqual(set(out[0]["properties"]),
                         {"length", "specificity", "stakes",
                          "frontload", "address"})
        self.assertIn(out[0]["weakest"], out[0]["properties"])
        self.assertTrue(out[0]["fix"])

    def test_ranks_a_file_of_titles(self):
        path = write_temp("My invoicing process explained\n"
                          "I billed 4 hours a week for formatting\n"
                          "Some thoughts on work\n")
        _, out = run_json("hookscore.py", path)
        self.assertEqual(len(out), 3)
        self.assertGreaterEqual(out[0]["score"], out[1]["score"])
        self.assertGreaterEqual(out[1]["score"], out[2]["score"])

    def test_empty_input_exits_two(self):
        proc = run_tool("hookscore.py", stdin="")
        self.assertEqual(proc.returncode, 2)


class TestCaptionLinter(unittest.TestCase):
    def test_good_description_is_ready(self):
        path = write_temp(DESCRIPTION)
        proc, out = run_json("caption_linter.py", path,
                             "--keywords", "invoice template")
        self.assertEqual(out["verdict"], "READY")
        self.assertEqual(proc.returncode, 0)

    def test_chapters_must_start_at_zero(self):
        bad = DESCRIPTION.replace("0:00", "0:30")
        _, out = run_json("caption_linter.py", write_temp(bad))
        self.assertEqual(out["verdict"], "FAIL")

    def test_chapters_must_increase(self):
        bad = DESCRIPTION.replace("3:40", "0:40")
        _, out = run_json("caption_linter.py", write_temp(bad))
        self.assertEqual(out["verdict"], "FAIL")

    def test_too_many_hashtags_fails(self):
        bad = DESCRIPTION + " ".join("#tag%d" % i for i in range(9)) + "\n"
        _, out = run_json("caption_linter.py", write_temp(bad))
        self.assertEqual(out["verdict"], "FAIL")

    def test_missing_search_phrase_is_flagged(self):
        _, out = run_json("caption_linter.py", write_temp(DESCRIPTION),
                          "--keywords", "tax spreadsheet")
        self.assertEqual(out["verdict"], "FAIL")

    def test_partly_present_phrase_warns(self):
        _, out = run_json("caption_linter.py", write_temp(DESCRIPTION),
                          "--keywords", "invoice spreadsheet")
        statuses = {c["name"]: c["status"] for c in out["checks"]}
        self.assertEqual(statuses["keyword:invoice spreadsheet"], "WARN")

    def test_multiple_asks_warn(self):
        bad = DESCRIPTION + "Subscribe and comment and share this.\n"
        _, out = run_json("caption_linter.py", write_temp(bad))
        statuses = {c["name"]: c["status"] for c in out["checks"]}
        self.assertEqual(statuses["asks"], "WARN")

    def test_placeholder_fails(self):
        bad = DESCRIPTION + "Price: {{your price}}\n"
        _, out = run_json("caption_linter.py", write_temp(bad))
        self.assertEqual(out["verdict"], "FAIL")


class TestContentScorer(unittest.TestCase):
    def test_reports_all_seven_dimensions(self):
        _, out = run_json("content_scorer.py", write_temp(GOOD_DRAFT),
                          "--type", "long",
                          "--keywords", "invoice template,formatting")
        self.assertEqual(set(out["dimensions"]),
                         {"packaging", "content", "retention",
                          "engagement", "search", "brand", "conversion"})

    def test_components_carry_a_basis(self):
        _, out = run_json("content_scorer.py", write_temp(GOOD_DRAFT))
        for dim in out["dimensions"].values():
            for comp in dim["components"].values():
                self.assertTrue(comp["basis"])
                self.assertGreaterEqual(comp["score"], 0)
                self.assertLessEqual(comp["score"], 100)

    def test_weakest_component_is_named_with_a_fix(self):
        _, out = run_json("content_scorer.py", write_temp(GOOD_DRAFT))
        self.assertIn(out["weakest"]["dimension"], out["dimensions"])
        self.assertTrue(out["weakest"]["fix"])

    def test_clean_draft_exits_zero(self):
        proc = run_tool("content_scorer.py", write_temp(GOOD_DRAFT))
        self.assertEqual(proc.returncode, 0)

    def test_unfilled_placeholder_fails(self):
        bad = GOOD_DRAFT + "\nIt saved me {{your number}} hours.\n"
        proc, out = run_json("content_scorer.py", write_temp(bad))
        self.assertEqual(proc.returncode, 1)
        self.assertTrue(any("placeholder" in f for f in out["fails"]))

    def test_prohibited_claim_fails_and_exits_one(self):
        with tempfile.TemporaryDirectory() as brand:
            with open(os.path.join(brand, "prohibited-claims.md"), "w") as f:
                f.write("**Prohibited phrases:** `guaranteed results`\n")
            with open(os.path.join(brand, "voice.md"), "w") as f:
                f.write("**Words I would never say out loud:** `synergy`\n")
            bad = GOOD_DRAFT + "\nThis template gives guaranteed results.\n"
            proc, out = run_json("content_scorer.py", write_temp(bad),
                                 "--brand", brand)
            self.assertEqual(proc.returncode, 1)
            self.assertEqual(out["dimensions"]["brand"]["score"], 0)

    def test_never_say_word_fails(self):
        with tempfile.TemporaryDirectory() as brand:
            with open(os.path.join(brand, "voice.md"), "w") as f:
                f.write("**Words I would never say out loud:** `synergy`\n")
            bad = GOOD_DRAFT + "\nThe synergy here is obvious.\n"
            proc, out = run_json("content_scorer.py", write_temp(bad),
                                 "--brand", brand)
            self.assertEqual(proc.returncode, 1)
            self.assertTrue(any("off-voice" in f for f in out["fails"]))

    def test_greeting_opener_warns(self):
        bad = GOOD_DRAFT.replace(
            "Opening: This invoice",
            "Opening: Hey guys welcome back, this invoice")
        _, out = run_json("content_scorer.py", write_temp(bad))
        self.assertTrue(any("greeting" in w for w in out["warnings"]))

    def test_dimensions_file_is_valid_with_the_spec_shape(self):
        dims = json.loads(read("intelligence/scoring/dimensions.json"))
        self.assertEqual(len(dims["scores"]), 7)
        total = sum(d["weight"] for d in dims["scores"].values())
        self.assertAlmostEqual(total, 1.0, places=6)
        for dim in dims["scores"].values():
            comp_total = sum(c["weight"]
                             for c in dim["components"].values())
            self.assertAlmostEqual(comp_total, 1.0, places=6)
            self.assertTrue(dim["ceiling_rule"])
        self.assertTrue(dims["overrides"])
        self.assertTrue(dims["output_contract"])


class TestHumanizer(unittest.TestCase):
    def test_removes_slop_words(self):
        _, out = run_json("humanizer.py", stdin=(
            "We leverage a robust system to delve into invoicing.\n"))
        self.assertNotIn("leverage", out["text"].lower())
        self.assertNotIn("delve", out["text"].lower())
        self.assertTrue(out["report"])

    def test_strips_invisible_characters(self):
        _, out = run_json("humanizer.py", stdin="Clean\u200b text here.\n")
        self.assertNotIn("\u200b", out["text"])

    def test_replaces_em_dash_with_plain_hyphen(self):
        _, out = run_json("humanizer.py", stdin="One thing — the clause.\n")
        self.assertNotIn("—", out["text"])
        self.assertIn("-", out["text"])

    def test_leaves_a_clean_draft_alone(self):
        text = "I billed four hours a week for formatting.\n"
        _, out = run_json("humanizer.py", stdin=text)
        self.assertEqual(out["text"], text)
        self.assertEqual(out["report"], [])


class TestDetector(unittest.TestCase):
    def test_clean_draft_scores_higher_than_slop(self):
        clean = ("I billed four hours a week for formatting. The clause "
                 "caused it. Here is the template that stopped it, filled "
                 "in with my real invoice from March.\n")
        slop = ("In today's fast-paced world, leveraging a robust and "
                "seamless system is crucial to unlock your potential and "
                "elevate your workflow to the next level!\n")
        _, good = run_json("detector.py", stdin=clean)
        _, bad = run_json("detector.py", stdin=slop)
        self.assertGreater(good["score"], bad["score"])

    def test_reports_five_checks(self):
        _, out = run_json("detector.py", stdin=GOOD_DRAFT)
        self.assertEqual(len(out["checks"]), 5)
        self.assertIn(out["weakest"], out["checks"])
        self.assertTrue(out["fix"])

    def test_compare_mode_reports_both(self):
        a = write_temp("We leverage synergy to unlock growth.\n")
        b = write_temp("I cut the greeting. Retention held.\n")
        proc, out = run_json("detector.py", a, b)
        self.assertEqual(len(out), 2)


class TestBeats(unittest.TestCase):
    def test_splits_a_script_into_beats(self):
        _, out = run_json("beats.py", write_temp(GOOD_DRAFT),
                          "--target", "600")
        self.assertGreater(len(out["beats"]), 5)
        self.assertGreater(out["total_seconds"], 0)
        self.assertIn("target_diff", out)

    def test_flags_a_long_beat(self):
        long_line = " ".join(["word"] * 120) + ".\n"
        _, out = run_json("beats.py", write_temp(long_line))
        self.assertTrue(out["long_beats"])
        self.assertTrue(out["weakest"])

    def test_counts_chapters(self):
        _, out = run_json("beats.py", write_temp(GOOD_DRAFT))
        self.assertEqual(out["chapters"], 3)

    def test_loop_echo_is_reported(self):
        script = ("Stop opening with your channel intro.\n"
                  "The greeting costs the click.\n"
                  "So stop opening with your channel intro.\n")
        _, out = run_json("beats.py", write_temp(script))
        self.assertIn("intro", out["loop_echo"])


SWIPE_TSV = ("title\tchannel\tviews\tlikes\tcomments\tformat\n"
             "I billed 4 hours a week for formatting\tA\t100000\t5000\t400\tlong\n"
             "My invoicing process explained\tB\t10000\t300\t20\tlong\n"
             "Stop opening with your channel intro\tC\t50000\t3000\t250\tlong\n"
             "Some thoughts on work\tD\t5000\t100\t5\tlong\n")


class TestSwipe(unittest.TestCase):
    def test_ranks_by_outlier_multiple(self):
        _, out = run_json("swipe.py", write_temp(SWIPE_TSV, ".tsv"))
        self.assertEqual(out["ranked"][0]["views"], 100000)
        self.assertGreater(out["ranked"][0]["outlier_multiple"], 1)

    def test_classifies_known_formulas(self):
        _, out = run_json("swipe.py", write_temp(SWIPE_TSV, ".tsv"))
        formulas = {r["title"]: r["formula"] for r in out["ranked"]}
        self.assertEqual(
            formulas["Stop opening with your channel intro"],
            "Negative Command")

    def test_counts_unclassified_titles(self):
        _, out = run_json("swipe.py", write_temp(SWIPE_TSV, ".tsv"))
        self.assertGreaterEqual(out["unclassified"], 1)

    def test_empty_table_exits_two(self):
        proc = run_tool("swipe.py", stdin="title\tviews\n")
        self.assertEqual(proc.returncode, 2)


ANALYTICS_TSV = (
    "title\tformat\tviews\tctr\tavg_view_min\tlikes\tcomments\tshares\tsubscribers\tpackaging_score\n"
    "Video one\tlong\t10000\t6.0\t4.5\t500\t80\t60\t40\t80\n"
    "Video two\tlong\t8000\t5.0\t4.0\t380\t60\t40\t30\t70\n"
    "Video three\tlong\t12000\t7.0\t5.0\t700\t110\t90\t55\t90\n"
    "Short one\tshort\t50000\t3.0\t0.4\t3000\t200\t300\t80\t60\n"
    "Short two\tshort\t40000\t2.5\t0.35\t2200\t150\t200\t60\t55\n"
    "Short three\tshort\t60000\t3.5\t0.45\t3800\t260\t380\t95\t65\n")


class TestAnalytics(unittest.TestCase):
    def test_computes_engagement_rate_per_video(self):
        _, out = run_json("analytics.py", write_temp(ANALYTICS_TSV, ".tsv"))
        first = out["videos"][0]
        self.assertAlmostEqual(first["engagement_rate"],
                               (500 + 80 + 60) / 10000, places=4)

    def test_names_the_weakest_lever(self):
        _, out = run_json("analytics.py", write_temp(ANALYTICS_TSV, ".tsv"))
        self.assertIn(out["weakest_lever"],
                      {"ctr", "retention", "comments", "shares",
                       "subscribers"})
        self.assertTrue(out["recommendation"])

    def test_format_medians_reported(self):
        _, out = run_json("analytics.py", write_temp(ANALYTICS_TSV, ".tsv"))
        self.assertEqual(set(out["format_medians"]), {"long", "short"})
        self.assertIn(out["best_format"], {"long", "short"})

    def test_packaging_correlation_reported(self):
        _, out = run_json("analytics.py", write_temp(ANALYTICS_TSV, ".tsv"))
        self.assertIsNotNone(out["packaging_ctr_correlation"])
        self.assertEqual(out["correlation_rows"], 6)

    def test_small_sample_says_so(self):
        small = ("title\tformat\tviews\tctr\n"
                 "One\tlong\t1000\t5.0\nTwo\tlong\t900\t4.0\n")
        _, out = run_json("analytics.py", write_temp(small, ".tsv"))
        self.assertTrue(out["small_sample"])
        self.assertIsNone(out["recommendation"])

    def test_empty_table_exits_two(self):
        proc = run_tool("analytics.py", stdin="title\tviews\n")
        self.assertEqual(proc.returncode, 2)


TRENDS_TSV = ("trend\tpillar\tcrowding\tage_days\tmomentum\n"
              "Invoice format wave\teducation\t30\t2\t80\n"
              "Old meme revival\tcomedy\t90\t20\t20\n"
              "Pricing topic surge\teducation\t55\t5\t60\n")


class TestTrendAnalyzer(unittest.TestCase):
    def test_ranks_by_the_score(self):
        _, out = run_json("trend_analyzer.py",
                          write_temp(TRENDS_TSV, ".tsv"),
                          "--pillars", "education,systems")
        self.assertEqual(out["ranked"][0]["trend"],
                         "Invoice format wave")

    def test_the_crowded_stale_trend_ranks_last(self):
        _, out = run_json("trend_analyzer.py",
                          write_temp(TRENDS_TSV, ".tsv"),
                          "--pillars", "education,systems")
        self.assertEqual(out["ranked"][-1]["trend"], "Old meme revival")
        self.assertEqual(out["ranked"][-1]["verdict"], "SKIP")

    def test_every_row_gets_a_verdict_and_components(self):
        _, out = run_json("trend_analyzer.py",
                          write_temp(TRENDS_TSV, ".tsv"),
                          "--pillars", "education")
        for row in out["ranked"]:
            self.assertIn(row["verdict"], {"MAKE", "CONSIDER", "SKIP"})
            self.assertEqual(len(row["components"]), 4)
            self.assertIn(row["weakest"], row["components"])
            self.assertTrue(row["fix"])

    def test_pillar_fit_moves_the_score(self):
        _, with_fit = run_json("trend_analyzer.py",
                               write_temp(TRENDS_TSV, ".tsv"),
                               "--pillars", "education,systems")
        _, without = run_json("trend_analyzer.py",
                              write_temp(TRENDS_TSV, ".tsv"),
                              "--pillars", "fitness")
        self.assertGreater(with_fit["ranked"][0]["score"],
                           without["ranked"][0]["score"])

    def test_empty_table_exits_two(self):
        proc = run_tool("trend_analyzer.py", stdin="trend\tcrowding\n")
        self.assertEqual(proc.returncode, 2)


class TestPack(unittest.TestCase):
    def test_every_tool_runs(self):
        tools = sorted(f for f in os.listdir(os.path.join(REPO, "tools"))
                       if f.endswith(".py"))
        self.assertEqual(len(tools), 9)
        for tool in tools:
            proc = run_tool(tool, "--help")
            self.assertEqual(proc.returncode, 0, tool)

    def test_every_skill_has_valid_frontmatter(self):
        for name in skill_dirs():
            text = read(os.path.join("skills", name, "SKILL.md"))
            self.assertTrue(text.startswith("---\n"), name)
            front = text.split("---", 2)[1]
            self.assertIn("name: " + name, front)
            self.assertRegex(front, r"description: .{80,}")

    def test_skill_files_refer_to_tools_that_exist(self):
        for name in skill_dirs():
            text = read(os.path.join("skills", name, "SKILL.md"))
            for path in re.findall(r"tools/[\w./-]+\.py", text):
                self.assertTrue(
                    os.path.exists(os.path.join(REPO, path)),
                    "%s refers to missing %s" % (name, path))

    def test_skill_files_refer_to_shared_files_that_exist(self):
        for name in skill_dirs():
            text = read(os.path.join("skills", name, "SKILL.md"))
            for path in re.findall(
                    r"(?:shared|intelligence)/[\w./-]+\.(?:md|json)", text):
                if path.startswith("shared/state/"):
                    continue  # runtime output, not a tracked file
                self.assertTrue(
                    os.path.exists(os.path.join(REPO, path)),
                    "%s refers to missing %s" % (name, path))

    def test_the_shared_guidelines_exist(self):
        for path in ("shared/guidelines/platform-facts.md",
                     "shared/guidelines/writing-rules.md",
                     "shared/templates/content-brief.md",
                     "shared/templates/hook-bank.md",
                     "shared/templates/output-receipt.md"):
            self.assertTrue(os.path.exists(os.path.join(REPO, path)), path)

    def test_the_intelligence_layer_has_a_spec_for_each_layer(self):
        for path in ("intelligence/scoring/dimensions.json",
                     "intelligence/hooks/hook-patterns.json",
                     "intelligence/retention/retention-patterns.json",
                     "intelligence/seo/seo-rules.json",
                     "intelligence/trends/trend-signals.json",
                     "intelligence/performance/performance-model.json"):
            data = json.loads(read(path))
            self.assertTrue(data, path)

    def test_brand_memory_has_all_eleven_files(self):
        base = os.path.join(REPO, "shared", "brand-memory")
        files = []
        for root, _dirs, names in os.walk(base):
            files += [n for n in names if n.endswith(".md")]
        self.assertEqual(len(files), 11)

    def test_knowledge_files_are_consistent(self):
        hooks = json.loads(read("shared/knowledge/hooks.json"))
        self.assertEqual(len(hooks["hooks"]), 26)
        for hook in hooks["hooks"]:
            re.compile(hook["match"])
        rubric = json.loads(read("shared/knowledge/profile_rubric.json"))
        self.assertEqual(sum(i["points"] for i in rubric["items"]), 100)
        slop = json.loads(read("shared/knowledge/slop.json"))
        self.assertTrue(slop["replacements"])

    def test_plugin_files_are_valid_and_consistent(self):
        plugin = json.loads(read(".claude-plugin/plugin.json"))
        market = json.loads(read(".claude-plugin/marketplace.json"))
        self.assertEqual(plugin["name"], "tubemind")
        self.assertEqual(market["name"], "serayu-mind")
        self.assertEqual(market["plugins"][0]["name"], "tubemind")

    def test_no_em_or_en_dashes_in_public_text(self):
        for root, _dirs, names in os.walk(REPO):
            if ".git" in root:
                continue
            for name in names:
                if name.endswith((".md", ".json", ".py")):
                    path = os.path.join(root, name)
                    with open(path, encoding="utf-8") as f:
                        text = f.read()
                    # The humanizer and detector name the characters
                    # they remove; everywhere else they are banned.
                    if name in ("humanizer.py", "detector.py",
                                "test_tools.py"):
                        continue
                    self.assertNotIn("—", text, path)
                    self.assertNotIn("–", text, path)

    def test_the_readme_skill_count_matches_the_repo(self):
        readme = read("README.md")
        m = re.search(r"(\d+) skills: one orchestrator", readme)
        self.assertIsNotNone(m)
        self.assertEqual(int(m.group(1)), len(skill_dirs()))

    def test_every_skill_is_listed_in_the_readme(self):
        readme = read("README.md")
        for name in skill_dirs():
            self.assertIn("`%s`" % name, readme)

    def test_the_readme_package_counts_match_the_repo(self):
        readme = read("README.md")
        self.assertIn("11 files in `shared/brand-memory/`", readme)
        self.assertIn("7 independent dimensions", readme)
        self.assertIn("9 Python tools", readme)
        m = re.search(r"(\d+) tests over the 9 tools", readme)
        self.assertIsNotNone(m)
        suite = unittest.TestLoader().loadTestsFromModule(
            sys.modules[__name__])
        self.assertEqual(int(m.group(1)), suite.countTestCases())

    def test_readme_banner_is_referenced_and_exists(self):
        readme = read("README.md")
        self.assertIn("assets/tubemind.png", readme)
        self.assertTrue(os.path.exists(
            os.path.join(REPO, "assets", "tubemind.png")))


if __name__ == "__main__":
    unittest.main(verbosity=2)
