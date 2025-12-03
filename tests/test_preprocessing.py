from nbresult import ChallengeResultTestCase


class TestPreprocessing(ChallengeResultTestCase):
    """Test data preprocessing steps"""

    def test_df_orders_created(self):
        """Check df_orders has correct columns"""
        expected = {'turnover_grocery', 'turnover_beauty', 'turnover_baby', 'turnover_home'}
        self.assertEqual(expected, self.result.df_orders_cols, "Hint: df_orders should have 4 turnover columns (fresh and promo_rate removed)")
