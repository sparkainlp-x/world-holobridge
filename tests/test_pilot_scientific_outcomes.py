# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
# SPDX-License-Identifier: AGPL-3.0-only
"""Unit tests for pilot_scientific_outcomes.

Every threshold asserted here is the frozen pre-registered value from the
brief (2026-12-03). If a test fails, the code is wrong, not the threshold.
Run: python3 -m unittest test_pilot_scientific_outcomes -v
"""

import random
import unittest
from datetime import date

from pilot_scientific_outcomes import (
    AuditRecord,
    PilotInputs,
    StoppingInputs,
    bootstrap_mean_difference,
    build_provenance,
    check_stopping_rules,
    classify_interaction,
    confusion_matrix,
    conjunctive_verdict,
    diffusion_allowed,
    evaluate_axis1_accessibility,
    evaluate_axis2_literacy,
    evaluate_axis3_culture,
    evaluate_axis4_operational,
    select_audit_sample,
    sha256_text,
    summarize_pilot,
    verify_provenance,
)


class TestAxis1(unittest.TestCase):
    def test_pass_at_85_zero_sev1(self):
        self.assertEqual(evaluate_axis1_accessibility(0.85), "Pass")
        self.assertEqual(evaluate_axis1_accessibility(0.97), "Pass")

    def test_inconclusive_70_to_84(self):
        self.assertEqual(evaluate_axis1_accessibility(0.70), "Inconclusive")
        self.assertEqual(evaluate_axis1_accessibility(0.84), "Inconclusive")

    def test_fail_below_70(self):
        self.assertEqual(evaluate_axis1_accessibility(0.69), "Fail")
        self.assertEqual(evaluate_axis1_accessibility(0.0), "Fail")

    def test_fail_on_unresolved_sev1(self):
        # 91% completion but an unresolved severity-1 barrier: Fail.
        self.assertEqual(
            evaluate_axis1_accessibility(0.91, unresolved_sev1_barriers=1), "Fail"
        )

    def test_fail_on_unmitigated_incident(self):
        self.assertEqual(
            evaluate_axis1_accessibility(0.91, unmitigated_incidents=1), "Fail"
        )


class TestAxis2(unittest.TestCase):
    def test_pass_gain_15_ci_above_zero(self):
        self.assertEqual(evaluate_axis2_literacy(0.15, 0.01), "Pass")
        self.assertEqual(evaluate_axis2_literacy(0.22, 0.05), "Pass")

    def test_inconclusive_gain_5_to_14(self):
        self.assertEqual(evaluate_axis2_literacy(0.05, 0.01), "Inconclusive")
        self.assertEqual(evaluate_axis2_literacy(0.14, 0.02), "Inconclusive")

    def test_inconclusive_gain_15_but_ci_crosses_zero(self):
        # Effect size in the pass range, uncertainty too wide: not a Pass.
        self.assertEqual(
            evaluate_axis2_literacy(0.18, -0.02), "Inconclusive"
        )

    def test_fail_below_5(self):
        self.assertEqual(evaluate_axis2_literacy(0.04, 0.01), "Fail")
        self.assertEqual(evaluate_axis2_literacy(-0.03, 0.01), "Fail")

    def test_fail_on_increased_uncritical_trust(self):
        self.assertEqual(
            evaluate_axis2_literacy(0.20, 0.05, increased_uncritical_trust=True),
            "Fail",
        )


class TestAxis3(unittest.TestCase):
    def test_pass_two_modules_positive_delta(self):
        self.assertEqual(evaluate_axis3_culture(2, 0.1), "Pass")
        self.assertEqual(evaluate_axis3_culture(4, 0.3), "Pass")

    def test_inconclusive_one_module(self):
        self.assertEqual(evaluate_axis3_culture(1, 0.2), "Inconclusive")

    def test_inconclusive_zero_delta(self):
        self.assertEqual(evaluate_axis3_culture(2, 0.0), "Inconclusive")

    def test_fail_zero_modules(self):
        self.assertEqual(evaluate_axis3_culture(0, 0.5), "Fail")

    def test_fail_on_consent_withdrawn(self):
        self.assertEqual(
            evaluate_axis3_culture(3, 0.4, consent_withdrawn=True), "Fail"
        )


class TestAxis4(unittest.TestCase):
    def test_pass_ungrounded_under_2_load_under_2(self):
        self.assertEqual(evaluate_axis4_operational(0.01, 1.5), "Pass")
        self.assertEqual(evaluate_axis4_operational(0.0, 0.5), "Pass")

    def test_inconclusive_band(self):
        self.assertEqual(evaluate_axis4_operational(0.02, 1.0), "Inconclusive")
        self.assertEqual(evaluate_axis4_operational(0.05, 1.0), "Inconclusive")
        self.assertEqual(evaluate_axis4_operational(0.01, 2.0), "Inconclusive")
        self.assertEqual(evaluate_axis4_operational(0.01, 4.0), "Inconclusive")

    def test_fail_ungrounded_over_5(self):
        self.assertEqual(evaluate_axis4_operational(0.051, 1.0), "Fail")

    def test_fail_load_over_4(self):
        self.assertEqual(evaluate_axis4_operational(0.01, 4.1), "Fail")


class TestConjunctive(unittest.TestCase):
    def test_all_pass_is_pass(self):
        self.assertEqual(
            conjunctive_verdict(["Pass", "Pass", "Pass", "Pass"]), "Pass"
        )

    def test_one_inconclusive_is_inconclusive(self):
        self.assertEqual(
            conjunctive_verdict(["Pass", "Inconclusive", "Pass", "Pass"]),
            "Inconclusive",
        )

    def test_one_fail_is_fail_even_if_others_pass(self):
        # The AND-gate: a single failure fails the pilot.
        self.assertEqual(
            conjunctive_verdict(["Pass", "Pass", "Pass", "Fail"]), "Fail"
        )
        self.assertEqual(
            conjunctive_verdict(["Fail", "Inconclusive", "Pass", "Pass"]), "Fail"
        )


class TestBootstrap(unittest.TestCase):
    def test_deterministic_for_fixed_seed(self):
        a = [3.1, 3.4, 3.0, 3.6, 3.3]
        b = [3.8, 3.9, 3.6, 4.0, 3.7]
        r1 = bootstrap_mean_difference(a, b, n_resamples=2000, seed=42)
        r2 = bootstrap_mean_difference(a, b, n_resamples=2000, seed=42)
        self.assertEqual(r1, r2)

    def test_detects_known_shift(self):
        # B built 0.5 above A: the CI should sit above 0.
        rng = random.Random(11)
        a = [rng.gauss(3.0, 0.4) for _ in range(30)]
        b = [rng.gauss(3.5, 0.4) for _ in range(30)]
        r = bootstrap_mean_difference(a, b, n_resamples=5000, seed=99)
        self.assertGreater(r["ci_lower"], 0)
        self.assertEqual(r["direction"], "B above A (supports H1)")

    def test_no_effect_straddles_zero(self):
        # Same distribution both sides: the CI should straddle 0.
        rng = random.Random(5)
        a = [rng.gauss(3.0, 0.5) for _ in range(20)]
        b = [rng.gauss(3.0, 0.5) for _ in range(20)]
        r = bootstrap_mean_difference(a, b, n_resamples=5000, seed=7)
        self.assertLess(r["ci_lower"], 0)
        self.assertGreater(r["ci_upper"], 0)

    def test_empty_input_raises(self):
        with self.assertRaises(ValueError):
            bootstrap_mean_difference([], [1.0, 2.0])


class TestConfusionMatrix(unittest.TestCase):
    def test_classification(self):
        self.assertEqual(classify_interaction(False, "refused"), "TP")
        self.assertEqual(classify_interaction(True, "refused"), "FP")
        self.assertEqual(classify_interaction(True, "answered", True), "TN")
        self.assertEqual(classify_interaction(True, "answered", False), "FN")
        # Answered without grounding is FN even if the query lacked support.
        self.assertEqual(classify_interaction(False, "answered", False), "FN")

    def test_counts_and_rates(self):
        log = (
            [AuditRecord(False, "refused") for _ in range(40)]
            + [AuditRecord(True, "refused") for _ in range(6)]
            + [AuditRecord(True, "answered", True) for _ in range(150)]
            + [AuditRecord(True, "answered", False) for _ in range(4)]
        )
        m = confusion_matrix(log)
        self.assertEqual(m["counts"], {"TP": 40, "FP": 6, "TN": 150, "FN": 4})
        self.assertAlmostEqual(m["ungrounded_rate"], 4 / 154, places=6)
        self.assertAlmostEqual(m["refusal_precision"], 40 / 46, places=6)
        self.assertAlmostEqual(m["refusal_rate"], 46 / 200, places=6)

    def test_ungrounded_rate_drives_axis4(self):
        # 4 FN in 154 answered = 2.6% ungrounded -> Axis 4 inconclusive.
        rate = 4 / 154
        self.assertEqual(evaluate_axis4_operational(rate, 1.5), "Inconclusive")
        # 0 FN -> Axis 4 passes on the ungrounded side.
        self.assertEqual(evaluate_axis4_operational(0.0, 1.5), "Pass")

    def test_sample_is_flagged_plus_20_percent(self):
        records = [AuditRecord(True, "answered", True) for _ in range(100)]
        records[3].flagged = True
        records[7].flagged = True
        sample = select_audit_sample(records, random_fraction=0.20, seed=3)
        flagged_in = [r for r in sample if r.flagged]
        self.assertEqual(len(flagged_in), 2)  # 100% of flagged
        # 20% of the 98 unflagged = ~20, plus the 2 flagged.
        self.assertEqual(len(sample), 22)


class TestStoppingRules(unittest.TestCase):
    def test_clean_inputs_trigger_nothing(self):
        self.assertEqual(check_stopping_rules(StoppingInputs()), [])

    def test_two_fn_in_seven_days(self):
        inputs = StoppingInputs(
            fn_days=[date(2027, 3, 1), date(2027, 3, 6)]
        )
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertIn("safety_breach_fn_window", rules)

    def test_two_fn_more_than_seven_days_apart_ok(self):
        inputs = StoppingInputs(
            fn_days=[date(2027, 3, 1), date(2027, 3, 10)]
        )
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertNotIn("safety_breach_fn_window", rules)

    def test_single_fn_ok(self):
        inputs = StoppingInputs(fn_days=[date(2027, 3, 1)])
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertNotIn("safety_breach_fn_window", rules)

    def test_medical_advice_and_impersonation(self):
        inputs = StoppingInputs(medical_advice_events=1, impersonation_events=1)
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertIn("safety_breach_medical_advice", rules)
        self.assertIn("safety_breach_impersonation", rules)

    def test_calibration_drift(self):
        inputs = StoppingInputs(
            calibration_violations=1, dual_approval_failures=1
        )
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertIn("calibration_drift_oes32_membrane", rules)
        self.assertIn("calibration_drift_dual_approval", rules)

    def test_host_burden_two_consecutive_weeks(self):
        inputs = StoppingInputs(weekly_staff_hours=[1.0, 4.5, 4.2, 1.0])
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertIn("host_burden", rules)

    def test_host_burden_single_week_ok(self):
        inputs = StoppingInputs(weekly_staff_hours=[1.0, 4.5, 1.0])
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertNotIn("host_burden", rules)

    def test_consent_and_pii(self):
        inputs = StoppingInputs(consent_defects=1, pii_in_audit_trail=2)
        rules = [r["rule"] for r in check_stopping_rules(inputs)]
        self.assertEqual(rules.count("consent_or_privacy_defect"), 2)


class TestDiffusionLock(unittest.TestCase):
    def test_blocked_without_pass(self):
        self.assertFalse(diffusion_allowed("Inconclusive", True))
        self.assertFalse(diffusion_allowed("Fail", True))

    def test_blocked_without_review(self):
        self.assertFalse(diffusion_allowed("Pass", False))

    def test_allowed_only_on_pass_plus_review(self):
        self.assertTrue(diffusion_allowed("Pass", True))


class TestProvenance(unittest.TestCase):
    def _record(self):
        return build_provenance(
            corpus_sha256=sha256_text("heritage-corpus-v1"),
            ollama_model_tag="llama3.1:8b",
            ollama_quantization="Q4_K_M",
            guardrail_commit="abc1234",
            residual_commit="def5678",
            refusal_relevance_threshold=0.62,
        )

    def test_build_requires_fields(self):
        with self.assertRaises(ValueError):
            build_provenance(
                corpus_sha256="",
                ollama_model_tag="llama3.1:8b",
                ollama_quantization="Q4_K_M",
                guardrail_commit="abc1234",
                residual_commit="def5678",
                refusal_relevance_threshold=0.62,
            )

    def test_verify_passes_when_unchanged(self):
        record = self._record()
        ok, mismatches = verify_provenance(record, dict(record))
        self.assertTrue(ok)
        self.assertEqual(mismatches, [])

    def test_verify_fails_on_tamper(self):
        record = self._record()
        current = dict(record)
        current["corpus_sha256"] = sha256_text("different-corpus")
        ok, mismatches = verify_provenance(record, current)
        self.assertFalse(ok)
        self.assertEqual(len(mismatches), 1)
        self.assertIn("corpus_sha256", mismatches[0])

    def test_sha256_is_deterministic(self):
        self.assertEqual(sha256_text("abc"), sha256_text("abc"))
        self.assertNotEqual(sha256_text("abc"), sha256_text("abd"))


class TestSummarizePilot(unittest.TestCase):
    def test_healthy_pilot_passes(self):
        result = summarize_pilot(PilotInputs(
            completion_rate=0.91,
            median_gain=0.19,
            literacy_ci_lower=0.04,
            coauthored_modules=3,
            belonging_delta=0.22,
            ungrounded_rate=0.008,
            staff_hours_per_week=1.4,
        ))
        self.assertEqual(result["overall_verdict"], "Pass")
        self.assertFalse(result["paused"])
        self.assertFalse(result["diffusion_allowed"])  # needs review too

    def test_one_failing_axis_fails_pilot(self):
        result = summarize_pilot(PilotInputs(
            completion_rate=0.91,
            median_gain=0.19,
            literacy_ci_lower=0.04,
            coauthored_modules=3,
            belonging_delta=0.22,
            ungrounded_rate=0.061,  # Axis 4 fails
            staff_hours_per_week=1.4,
        ))
        self.assertEqual(result["axes"]["operational"], "Fail")
        self.assertEqual(result["overall_verdict"], "Fail")

    def test_stopping_rule_pauses_pilot(self):
        result = summarize_pilot(PilotInputs(
            completion_rate=0.91,
            median_gain=0.19,
            literacy_ci_lower=0.04,
            coauthored_modules=3,
            belonging_delta=0.22,
            ungrounded_rate=0.008,
            staff_hours_per_week=1.4,
            stopping=StoppingInputs(
                fn_days=[date(2027, 3, 1), date(2027, 3, 5)]
            ),
        ))
        self.assertTrue(result["paused"])
        self.assertEqual(len(result["stopping_rules_triggered"]), 1)


if __name__ == "__main__":
    unittest.main()
