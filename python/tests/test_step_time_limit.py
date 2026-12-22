"""The step-by-step derivation has no limit of its own in the browser; the scheduler gives it one."""

import time
import unittest

import calculation
import integral_dispatcher
import teaching_steps
from parser_utils import evaluate_symbolic_function, x_sym


def auto(function, lower="", upper=""):
    context = calculation.read_context(function, "", lower, upper)
    path = calculation.choose_path("Auto", context)
    return calculation.auto_result(path, context, timeout=None)


class StepTimeLimitTests(unittest.TestCase):
    def test_the_rules_answer_when_the_derivation_goes_on_and_on(self):
        for function, expected in (
            ("tan(x)*log(abs(sec(x)))", "log(Abs(sec(x)))**2/2"),
            ("(1-2*x)/((1+x)^2*x^(2/3))", "3*x**(1/3)/(x + 1)"),
            (
                "log(log(x))*log(log(log(x)))/(x*log(x))",
                "log(log(x))**2*log(log(log(x)))/2 - log(log(x))**2/4",
            ),
        ):
            with self.subTest(function=function):
                started = time.monotonic()
                self.assertEqual(auto(function)["raw_result"], expected)
                limit = integral_dispatcher.STEP_SECONDS + 4
                self.assertLess(time.monotonic() - started, limit)

    def test_a_stopped_derivation_leaves_nothing_behind(self):
        from solving.integrals import manualintegrate

        before = manualintegrate.integral_steps
        expr = evaluate_symbolic_function("x*exp(x)*sin(x)")
        with teaching_steps.time_limit(0) as limit:
            teaching_steps.derive_antiderivative(expr, x_sym)
        self.assertTrue(limit.reached)
        self.assertIs(manualintegrate.integral_steps, before)
        self.assertFalse(manualintegrate._integral_cache)
        self.assertIsNotNone(teaching_steps.derive_antiderivative(expr, x_sym))

    def test_ordinary_integrals_keep_their_steps(self):
        for function in ("x*exp(x)", "exp(2*x)*cos(3*x)", "x^3/(x^2-4)"):
            with self.subTest(function=function):
                self.assertTrue(auto(function)["teaching_steps"])


if __name__ == "__main__":
    unittest.main()
