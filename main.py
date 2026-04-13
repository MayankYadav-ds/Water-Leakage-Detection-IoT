"""CLI demonstration script for the water leakage detection system."""

from __future__ import annotations

from pprint import pprint

from app.detector import LeakDetectionService


def print_demo_result(title: str, result: dict[str, object]) -> None:
    """Format one detection result for terminal output."""

    print(f"\n{title}")
    print("-" * len(title))
    print(
        f"Timestamp: {result['timestamp']} | Status: {result['status']} | "
        f"Location: {result['location']} | Alert: {result['is_alert']} | "
        f"Alert State: {result['alert_state']}"
    )
    print(
        f"Anomaly Score: {result['anomaly_score']} | Threshold: {result['threshold']} | "
        f"Expected Label: {result['expected_label']}"
    )
    if result["expected_leak_node"]:
        print(f"Expected Leak Node: {result['expected_leak_node']}")
    print("Pressure Values:")
    pprint(result["pressure"])
    print("Flow Values:")
    pprint(result["flow"])
    if result["alert_logs"]:
        print("Alert Logs:")
        pprint(result["alert_logs"])


def main() -> None:
    """Train or load the model, run demo detections, and show database output."""

    service = LeakDetectionService()
    training_summary = service.bootstrap()

    print("Model and database are ready.")
    print("Training summary:")
    pprint(training_summary)

    normal_result = service.simulate_and_detect(step=10, leak=False)
    leak_result_node_2 = service.simulate_and_detect(step=20, leak=True, leak_node="node_2")
    leak_result_node_3 = service.simulate_and_detect(step=30, leak=True, leak_node="node_3")

    print_demo_result("Scenario 1: Normal Network Behaviour", normal_result)
    print_demo_result("Scenario 2: Leak Near Node 2", leak_result_node_2)
    print_demo_result("Scenario 3: Leak Near Node 3", leak_result_node_3)

    latest_record = service.get_latest_record()
    history = service.get_history(limit=5)
    alert_history = service.get_alert_history(limit=5)
    active_alerts = service.get_active_alerts(limit=5)

    print("\nLatest stored record:")
    pprint(latest_record)
    print(f"\nHistory records available in recent query: {len(history)}")
    print(f"Alert log entries available in recent query: {len(alert_history)}")
    print(f"Pending alerts available in recent query: {len(active_alerts)}")


if __name__ == "__main__":
    main()
