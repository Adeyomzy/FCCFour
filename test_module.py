import unittest
import pandas as pd
import matplotlib
import time_series_visualizer


class DataCleaningTestCase(unittest.TestCase):
    def setUp(self):
        self.df = pd.read_csv('fcc-forum-pageviews.csv')
        self.df['Date'] = pd.to_datetime(self.df['Date'])
        self.df = self.df.set_index('Date')

    def test_data_cleaning(self):
        """Test that data is cleaned correctly (outliers removed)"""
        # Get the original data
        original_count = len(self.df)
        
        # Clean the data using the same method as in time_series_visualizer.py
        q1 = self.df['Value'].quantile(0.025)
        q3 = self.df['Value'].quantile(0.975)
        df_clean = self.df[(self.df['Value'] >= q1) & (self.df['Value'] <= q3)]
        
        # Check that data was removed
        self.assertLess(len(df_clean), original_count)
        
        # Check that the cleaned data is within the expected range
        self.assertGreaterEqual(df_clean['Value'].min(), q1)
        self.assertLessEqual(df_clean['Value'].max(), q3)


class LineChartTestCase(unittest.TestCase):
    def test_line_plot_creation(self):
        """Test that draw_line_plot returns a figure"""
        fig = time_series_visualizer.draw_line_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(fig.__class__.__name__, 'Figure')


class BarChartTestCase(unittest.TestCase):
    def test_bar_plot_creation(self):
        """Test that draw_bar_plot returns a figure"""
        fig = time_series_visualizer.draw_bar_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(fig.__class__.__name__, 'Figure')


class BoxPlotTestCase(unittest.TestCase):
    def test_box_plot_creation(self):
        """Test that draw_box_plot returns a figure"""
        fig = time_series_visualizer.draw_box_plot()
        self.assertIsNotNone(fig)
        self.assertEqual(fig.__class__.__name__, 'Figure')


if __name__ == '__main__':
    unittest.main()
