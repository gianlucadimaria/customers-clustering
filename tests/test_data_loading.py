from nbresult import ChallengeResultTestCase


class TestDataLoading(ChallengeResultTestCase):
    """Test data loading and initial cleaning"""

    def test_dataframe_loaded(self):
        """Check dataframe was loaded successfully"""
        self.assertGreater(self.result.df_rows, 10000, "Hint: Should load at least 10,000 rows")

    def test_correct_columns(self):
        """Check all expected columns present"""
        expected_cols = {'turnover_grocery', 'turnover_beauty', 'turnover_baby', 'turnover_home', 'turnover_fresh', 'promo_rate'}
        self.assertEqual(expected_cols, self.result.df_columns, f"Hint: Missing columns: {expected_cols - self.result.df_columns}")

    def test_no_nulls_after_fillna(self):
        """Check all nulls filled"""
        self.assertEqual(self.result.null_count, 0, "Hint: Should have no null values after fillna()")
