"""Lab 05: Faros 2x PR Volume + Semgrep 85% AI False-Positive Queue Saturation."""
from __future__ import annotations

def simulate() -> dict:
    cap = 40.0
    def util(prs, hrs, fp):
        triage = 0.25 * (fp / max(0.10, 1.0 - 0.7 * fp))
        return round((prs * (hrs + triage)) / cap * 100, 1)
    base_u = util(20.0, 1.2, 0.05)
    noisy_u = util(39.6, 1.0, 0.85)
    gated_u = util(39.6, 0.65, 0.12)
    return {
        "lab_id": "lab05_security_review_and_understanding_bottleneck",
        "topic": "05-security-review-and-understanding-bottleneck",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "baseline_queue_util_pct": base_u,
            "ai_2x_raw_85fp_queue_util_pct": noisy_u,
            "ai_2x_sast_scoped_queue_util_pct": gated_u,
        },
        "takeaway": f"2x PR volume + 85% FP AI scanner pushes review load from {base_u}% to {noisy_u}% (saturated); deterministic SAST + scoped diffs restore it to {gated_u}%.",
    }
