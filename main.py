import time_series_visualizer
import unittest

# Import tests
from test_module import DataCleaningTestCase, LineChartTestCase, BarChartTestCase, BoxPlotTestCase

if __name__ == '__main__':
    # Run the visualization functions
    print("Drawing line plot...")
    time_series_visualizer.draw_line_plot()
    
    print("Drawing bar plot...")
    time_series_visualizer.draw_bar_plot()
    
    print("Drawing box plots...")
    time_series_visualizer.draw_box_plot()
    
    print("\nAll plots created successfully!")
    print("\nRunning tests...")
    
    # Create a test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    suite.addTests(loader.loadTestsFromTestCase(DataCleaningTestCase))
    suite.addTests(loader.loadTestsFromTestCase(LineChartTestCase))
    suite.addTests(loader.loadTestsFromTestCase(BarChartTestCase))
    suite.addTests(loader.loadTestsFromTestCase(BoxPlotTestCase))
    
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)
