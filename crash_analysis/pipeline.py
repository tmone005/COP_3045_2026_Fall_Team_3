
"""Coordinate the Chicago traffic crash analysis workflow."""

from pathlib import Path

import pandas as pd

from .analysis import (
    analyze_categories,
    analyze_injuries,
    analyze_speed,
    analyze_time,
    calculate_summary,
)
from .data_cleaning import (
    clean_crashes,
    clean_vehicles,
    merge_datasets,
)
from .data_loader import load_datasets
from .report import build_pdf_report
from .visualization import generate_visualizations


class CrashAnalysisPipeline:
    """Manage the complete crash analysis application."""

    def __init__(
        self,
        data_directory: str | Path,
        output_directory: str | Path,
    ) -> None:
        """Set input and output paths for the analysis."""
        self._data_directory = Path(data_directory)
        self._output_directory = Path(output_directory)
        self._data: pd.DataFrame | None = None
        self._summary: dict[str, int | float] | None = None

    @property
    def summary(self) -> dict[str, int | float]:
        """Return a copy of the latest analysis summary."""
        if self._summary is None:
            raise RuntimeError(
                "No summary available. Run the pipeline first."
            )
        return self._summary.copy()

    def load_and_prepare(self) -> pd.DataFrame:
        """Load, clean, and combine the two datasets."""
        crashes, vehicles = load_datasets(self._data_directory)

        cleaned_crashes = clean_crashes(crashes)
        vehicle_counts = clean_vehicles(vehicles)

        self._data = merge_datasets(
            cleaned_crashes,
            vehicle_counts,
        )

        if self._data.empty:
            raise ValueError(
                "No valid crash records remain after cleaning."
            )

        return self._data.copy()

    def _analyze_data(
        self,
        data: pd.DataFrame,
    ) -> tuple[
        dict[str, pd.DataFrame],
        dict[str, pd.DataFrame],
        dict[str, pd.DataFrame],
        pd.DataFrame,
    ]:
        """Calculate the summary and detailed analysis results."""
        self._summary = calculate_summary(data)

        return (
            analyze_categories(data),
            analyze_injuries(data),
            analyze_time(data),
            analyze_speed(data),
        )

    def _create_charts(
        self,
        categories: dict[str, pd.DataFrame],
        injuries: dict[str, pd.DataFrame],
        time_results: dict[str, pd.DataFrame],
        speed_results: pd.DataFrame,
    ) -> list[Path]:
        """Generate and save the analysis charts."""
        return generate_visualizations(
            categories=categories,
            injuries=injuries,
            time_results=time_results,
            speed_results=speed_results,
            output_directory=self._output_directory / "figures",
        )

    def _generate_report(
        self,
        categories: dict[str, pd.DataFrame],
        injuries: dict[str, pd.DataFrame],
        time_results: dict[str, pd.DataFrame],
        speed_results: pd.DataFrame,
        charts: list[Path],
    ) -> Path:
        """Generate the final PDF report."""
        return build_pdf_report(
            summary=self.summary,
            categories=categories,
            injuries=injuries,
            time_results=time_results,
            speed_results=speed_results,
            charts=charts,
            output_path=self._output_directory
            / "Chicago_Traffic_Crashes_Report.pdf",
        )

    def run(self) -> Path:
        """Coordinate the complete analysis workflow."""
        self._output_directory.mkdir(
            parents=True,
            exist_ok=True,
        )

        data = self.load_and_prepare()

        categories, injuries, time_results, speed_results = (
            self._analyze_data(data)
        )

        charts = self._create_charts(
            categories,
            injuries,
            time_results,
            speed_results,
        )

        return self._generate_report(
            categories,
            injuries,
            time_results,
            speed_results,
            charts,
        )
