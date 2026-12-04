import unittest
from core import validate_k8s_workload

class TestK8sValidator(unittest.TestCase):
    def test_detects_missing_limits(self):
        bad = validate_k8s_workload({"kind": "Pod", "spec": {"containers": [{"name": "web", "image": "nginx:latest"}]}})
        self.assertFalse(bad["passed"])
        good = validate_k8s_workload({"kind": "Pod", "spec": {"containers": [{"name": "web", "image": "nginx:1.27", "resources": {"limits": {"cpu": "500m", "memory": "256Mi"}}, "readinessProbe": {}, "livenessProbe": {}}]}})
        self.assertTrue(good["passed"])

if __name__ == "__main__":
    unittest.main()
