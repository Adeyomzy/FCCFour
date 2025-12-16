import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from datetime import datetime

# Load data
df = pd.read_csv('fcc-forum-pageviews.csv')
df['Date'] = pd.to_datetime(df['Date'])
df = df.set_index('Date')

# Clean data by removing outliers (top 2.5% and bottom 2.5%)
q1 = df['Value'].quantile(0.025)
q3 = df['Value'].quantile(0.975)
df = df[(df['Value'] >= q1) & (df['Value'] <= q3)]


def draw_line_plot():
    # Create a copy of the dataframe for the plot
    df_line = df.copy()
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(12, 6))
    
    # Plot the line chart
    ax.plot(df_line.index, df_line['Value'], linewidth=1, color='#1f77b4')
    
    # Set labels and title
    ax.set_xlabel('Date')
    ax.set_ylabel('Page Views')
    ax.set_title('Daily freeCodeCamp Forum Page Views 5/2016-12/2019')
    
    # Save the image
    fig.savefig('line_plot.png')
    return fig


def draw_bar_plot():
    # Create a copy of the dataframe for the plot
    df_bar = df.copy()
    
    # Extract year and month
    df_bar['Year'] = df_bar.index.year
    df_bar['Month'] = df_bar.index.month
    
    # Calculate average page views by year and month
    df_bar_grouped = df_bar.groupby(['Year', 'Month'])['Value'].mean().unstack()
    
    # Create figure and axis
    fig, ax = plt.subplots(figsize=(10, 6))
    
    # Create the bar plot
    x = range(len(df_bar_grouped.index))
    width = 0.09
    
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    
    for i, month in enumerate(df_bar_grouped.columns):
        offset = width * (i - 5.5)
        ax.bar([j + offset for j in x], df_bar_grouped[month], width, label=months[month - 1])
    
    # Set labels and title
    ax.set_xlabel('Years')
    ax.set_ylabel('Average Page Views')
    ax.set_xticks(x)
    ax.set_xticklabels(df_bar_grouped.index)
    ax.legend(title='Months', loc='upper left')
    
    # Save the image
    fig.savefig('bar_plot.png')
    return fig


def draw_box_plot():
    # Create a copy of the dataframe for the plot
    df_box = df.copy()
    
    # Extract year and month
    df_box['Year'] = df_box.index.year
    df_box['Month'] = df_box.index.month
    
    # Create month names
    df_box['Month_Name'] = df_box['Month'].apply(lambda x: ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                                              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'][x - 1])
    
    # Create subplots
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))
    
    # Year-wise box plot
    sns.boxplot(data=df_box, x='Year', y='Value', ax=axes[0])
    axes[0].set_title('Year-wise Box Plot (Trend)')
    axes[0].set_xlabel('Year')
    axes[0].set_ylabel('Page Views')
    
    # Month-wise box plot
    sns.boxplot(data=df_box, x='Month_Name', y='Value', ax=axes[1], order=['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 
                                                                              'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'])
    axes[1].set_title('Month-wise Box Plot (Seasonality)')
    axes[1].set_xlabel('Month')
    axes[1].set_ylabel('Page Views')
    
    # Save the image
    fig.savefig('box_plot.png')
    return fig
