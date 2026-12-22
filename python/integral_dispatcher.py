"""Browser dispatch. The page controls cancellation and worker deadlines."""

import time

import calculation
import integral_analysis
from integration_engine import CalculationCancelled


def run_auto(path, context, *, timeout=None, cancel=None):
    analysis = integral_analysis.analyze(context)
    result = calculation.analysis_decision(path, context, analysis)
    if result is None and not context["lower"]:
        result = _teaching(context)
    if result is None:
        from symbolic_methods import SymbolicTimeoutError

        try:
            out = calculation.exact_attempt(context, timeout=timeout, cancel=cancel)
            result = calculation.finish_exact(path, context, out, cancel=cancel)
            if calculation.written_with_i(path, result):
                result = _real_form(path, context, result, cancel)
        except SymbolicTimeoutError:
            if not calculation.falls_back_on_timeout(path, context):
                raise
            result = calculation.numerical_fallback_result(context, path, cancel=cancel)
            from value_recognition import recognize_value

            value = result["numeric"][0] if path == "improper" else result["numeric_value"]
            if form := recognize_value(context, value, cancel):
                result["recognized"] = form
        if (
            result.get("kind") == "indefinite"
            and result.get("raw_type") == "exact"
            and not _trusted(context, result["raw_result"])
        ):
            result = dict(
                kind="indefinite",
                shown_func=context["resolved_func"],
                display_str=calculation.NO_CLOSED_FORM,
                raw_result="",
                raw_type="unevaluated",
                numeric_value=None,
                closed_form=False,
            )
    return {**result, "analysis": analysis}


def _real_form(path, context, result, cancel):
    """A real value that SymPy wrote with i, as a product of powers of pi when it is one.

    Runs in the page's worker, so only the search that takes milliseconds is used.
    """
    from value_recognition import _identify

    try:
        number = calculation.numerical_fallback_result(context, path, cancel=cancel)
    except ValueError:
        return result
    value = number["numeric"][0] if path == "improper" else number["numeric_value"]
    try:
        form = _identify(
            context["resolved_func"], context["lower"], context["upper"], value, products_only=True
        )
    except Exception:
        form = None
    return {**number, "recognized": form} if form else result


def _teaching(context):
    from formatting import pretty_math_str

    func = context["resolved_func"]
    try:
        lesson = calculation._derive_lesson(func)
    except CalculationCancelled:
        raise
    except Exception:
        lesson = None
    # The derivation is checked as it is built; odd roots are checked on their real branch.
    if lesson is None or not calculation._real_branch_ok(func, lesson[0]):
        return None
    text, steps = lesson
    return {
        "kind": "indefinite",
        "shown_func": func,
        "display_str": pretty_math_str(calculation._parse_answer(text)),
        "raw_result": text,
        "raw_type": "exact",
        "numeric_value": None,
        "closed_form": True,
        "teaching_steps": steps,
    }


def _trusted(context, form_text: str) -> bool:
    """An antiderivative passes the shared check; one that cannot be checked
    passes only when no odd root makes its real branch doubtful."""
    import verification

    verdict = verification.verify(
        "exact", context, {"kind": "indefinite", "raw_result": str(form_text)}
    )
    if verdict == "unchecked":
        return calculation._real_branch_ok(context["resolved_func"], str(form_text))
    return verdict == "passed"


_ANALYZE = object()


def run_single(engine, path, context, *, timeout, cancel=None, analysis=_ANALYZE) -> dict:
    """A plan of one stage, the engine the user chose: its verified answer or why it has none."""
    import engine_choice

    if engine not in engine_choice.SYMBOLIC_ENGINES:
        return engine_choice._failure(engine, path, context, "unavailable")
    if analysis is _ANALYZE:
        analysis = integral_analysis.analyze(context)
    decided = calculation.analysis_decision(path, context, analysis)
    if decided is not None and _divergent(decided):
        # A pole in the interval: no engine's F(b) − F(a) may stand for this integral.
        result = {
            **decided,
            "engine": engine,
            "engine_check": "unchecked",
            "decided_by": "analysis",
        }
    else:
        result = engine_choice._engine_answer(engine, path, context, timeout=timeout, cancel=cancel)
    if analysis is not None:
        result["analysis"] = analysis
    return result


def _divergent(result) -> bool:
    return result.get("raw_type", result.get("type")) == "divergent"


def run_compare(
    path, context, *, timeout, cancel=None
) -> tuple[dict, list[tuple[str, dict, float]]]:
    """Every engine after one shared analysis: (analysis, [(engine, result, seconds)])."""
    import engine_choice

    analysis = integral_analysis.analyze(context)
    results = []
    for engine in engine_choice.SYMBOLIC_ENGINES:
        started = time.monotonic()
        result = run_single(
            engine, path, context, timeout=timeout, cancel=cancel, analysis=analysis
        )
        results.append((engine, result, time.monotonic() - started))
    return analysis, results
