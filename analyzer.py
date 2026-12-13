import json
import logging
import os
from typing import Dict, Any, List

logger = logging.getLogger("Analyzer")

class SystemAnalyzer:
    def __init__(self, config_path: str = "config.json"):
        self.config_path = config_path
        self.config = self._load_config()

    def _load_config(self) -> Dict[str, Any]:
        default_config = {
            "analysis_mode": "global",
            "threshold": 0.75,
            "metrics": ["performance", "stability", "security"]
        }
        try:
            if os.path-exists(self.config_path):
                with open(self.config_path, "r", encoding="utf-8") as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        default_config.update(data)
            else:
                with open(self.config_path, "w", encoding="utf-8") as f:
                    json.dump(default_config, f, indent=4)
        except Exception as e:
            logger.error(f"Config load error: {e}. Using default config.")
        return default_config

    def analyze_data(self, raw_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        try:
            if not raw_data:
                return {
                    "status": "warning",
                    "message": "No data provided for analysis.",
                    "score": 0.0,
                    "details": {}
                }

            total_items = len(raw_data)
            valid_items = 0
            metric_scores = {metric: 0.0 for metric in self.config.get("metrics", [])}

            for item in raw_data:
                try:
                    if not isinstance(item, dict):
                        continue
                    valid_items += 1
                    for metric in metric_scores:
                        if metric in item and isinstance(item[metric], (int, float)):
                            metric_scores[metric] += float(item[metric])
                except Exception as inner_e:
                    logger.warning(f"Skipping malformed item: {inner_e}")
                    continue

            if valid_items > 0:
                for metric in metric_scores:
                    metric_scores[metric] = round(metric_scores[metric] / valid_items, 4)

            overall_score = round(sum(metric_scores.values()) / max(len(metric_scores), 1), 4)
            threshold = self.config.get("threshold", 0.75)
            status = "success" if overall_score >= threshold else "suboptimal"

            return {
                "status": status,
                "score": overall_score,
                "threshold": threshold,
                "metrics_evaluated": metric_scores,
                "total_processed": valid_items
            }

        except Exception as e:
            logger.error(f"Critical error during analysis: {e}")
            return {
                "status": "error",
                "message": str(e),
                "score": 0.0,
                "details": {}
            }

    def evaluate_system_health(self) -> Dict[str, Any]:
        try:
            # Mocking system health check metrics for global mode
            mock_data = [
                {"performance": 0.85, "stability": 0.90, "security": 0.80},
                {"performance": 0.80, "stability": 0.88, "security": 0.82}
            ]
            return self.analyze_data(mock_data)
        except Exception as e:
            logger.error(f"Health evaluation failed: {e}")
            return {
                "status": "error",
                "message": str(e),
                "score": 0.0
            }