"""Tests for AutoRAG Benchmark & Retrieval Precision Optimizer."""

import pytest
from ledgergpt.autorag_benchmark import (
    AutoRAGBenchmarkRunner,
    QueryBenchmarkSample,
    STANDARD_FINANCIAL_BENCHMARK_SUITE,
)


def test_autorag_benchmark_execution():
    runner = AutoRAGBenchmarkRunner()
    results = runner.run_benchmark()

    assert results["total_queries"] == len(STANDARD_FINANCIAL_BENCHMARK_SUITE)
    assert results["passed_count"] == len(STANDARD_FINANCIAL_BENCHMARK_SUITE)
    assert results["accuracy_percent"] == 100.0
    # Rule based parsing should execute in sub-millisecond time
    assert results["avg_latency_ms"] < 5.0
    assert results["zero_hallucination_score"] == 1.0


def test_autorag_benchmark_custom_samples():
    custom_samples = [
        QueryBenchmarkSample(
            query_id="TEST01",
            query="Get top 3 debtors for FY 2024-25",
            expected_category="AGING",
            expected_fy="FY 2024-25",
            expected_top_n=3,
        ),
        QueryBenchmarkSample(
            query_id="TEST02",
            query="Find round sum transactions without FY",
            expected_category="FORENSIC",
            expected_fy=None,
            expected_top_n=10,
        ),
    ]

    runner = AutoRAGBenchmarkRunner(samples=custom_samples)
    results = runner.run_benchmark()

    assert results["total_queries"] == 2
    assert results["passed_count"] == 2
    assert results["accuracy_percent"] == 100.0


def test_autorag_summary_report():
    runner = AutoRAGBenchmarkRunner()
    report = runner.print_summary_report()
    assert "AutoRAG Financial Query Benchmark Report" in report
    assert "100.0%" in report
