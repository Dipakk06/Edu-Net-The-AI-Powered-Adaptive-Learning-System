from django.test import SimpleTestCase

from adaptive_engine.ml_models import predict_failure_probability


class RiskModelTests(SimpleTestCase):
    def test_low_scores_increase_risk(self):
        risk = predict_failure_probability([40, 30], login_count=1, avg_watch_ratio=0.5)
        self.assertGreater(risk, 0.7)

    def test_high_scores_reduce_risk(self):
        risk = predict_failure_probability([95, 90], login_count=8, avg_watch_ratio=0.95)
        self.assertLess(risk, 0.4)
