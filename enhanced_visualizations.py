import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import pandas as pd

# Set professional style
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

def plot_revenue_concentration_enhanced(customer_df):
    """
    Enhanced Pareto analysis with annotations
    """
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))
    
    # Sort by revenue
    sorted_df = customer_df.sort_values('monetary', ascending=False).reset_index(drop=True)
    sorted_df['cumulative_revenue'] = sorted_df['monetary'].cumsum()
    sorted_df['cumulative_pct'] = sorted_df['cumulative_revenue'] / sorted_df['monetary'].sum() * 100
    sorted_df['customer_pct'] = (sorted_df.index + 1) / len(sorted_df) * 100
    
    # Lorenz Curve
    ax1.plot(sorted_df['customer_pct'], sorted_df['cumulative_pct'], 
             linewidth=3, color='steelblue', label='Actual')
    ax1.plot([0, 100], [0, 100], 'r--', linewidth=2, label='Perfect Equality')
    ax1.fill_between(sorted_df['customer_pct'], sorted_df['cumulative_pct'], 
                      alpha=0.3, color='steelblue')
    
    # Add 20/80 markers
    top_20_idx = int(len(sorted_df) * 0.2)
    top_20_revenue_pct = sorted_df.iloc[top_20_idx]['cumulative_pct']
    
    ax1.axvline(x=20, color='green', linestyle='--', alpha=0.7, linewidth=2)
    ax1.axhline(y=top_20_revenue_pct, color='green', linestyle='--', alpha=0.7, linewidth=2)
    ax1.scatter([20], [top_20_revenue_pct], color='green', s=200, zorder=5, edgecolors='black', linewidth=2)
    ax1.annotate(f'Top 20% = {top_20_revenue_pct:.1f}%', 
                xy=(20, top_20_revenue_pct), 
                xytext=(30, top_20_revenue_pct - 15),
                fontsize=12, fontweight='bold',
                bbox=dict(boxstyle='round,pad=0.5', facecolor='wheat', alpha=0.8),
                arrowprops=dict(arrowstyle='->', lw=2))
    
    ax1.set_xlabel('Cumulative % of Customers', fontsize=13, fontweight='bold')
    ax1.set_ylabel('Cumulative % of Revenue', fontsize=13, fontweight='bold')
    ax1.set_title('Revenue Concentration Curve (Lorenz)', fontsize=15, fontweight='bold', pad=20)
    ax1.legend(fontsize=11, loc='lower right')
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0, 100)
    ax1.set_ylim(0, 100)
    
    # Calculate Gini coefficient
    gini = 1 - 2 * np.trapz(sorted_df['cumulative_pct']/100, sorted_df['customer_pct']/100)
    ax1.text(0.02, 0.98, f'Gini Coefficient: {gini:.3f}', 
             transform=ax1.transAxes, fontsize=11, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))
    
    # Top customers bar chart
    top_n = 20
    top_customers = sorted_df.head(top_n)
    
    bars = ax2.barh(range(len(top_customers)), top_customers['monetary'], 
                    color=plt.cm.RdYlGn(np.linspace(0.3, 0.9, len(top_customers))))
    
    ax2.set_yticks(range(len(top_customers)))
    ax2.set_yticklabels([f'Customer {i+1}' for i in range(len(top_customers))])
    ax2.set_xlabel('Total Revenue (£)', fontsize=13, fontweight='bold')
    ax2.set_title(f'Top {top_n} Customers by Revenue', fontsize=15, fontweight='bold', pad=20)
    ax2.invert_yaxis()
    ax2.grid(True, alpha=0.3, axis='x')
    
    # Add value labels
    for i, (bar, val) in enumerate(zip(bars, top_customers['monetary'])):
        ax2.text(val, bar.get_y() + bar.get_height()/2, 
                f' £{val:,.0f}', 
                va='center', fontsize=9, fontweight='bold')
    
    plt.tight_layout()
    return fig


def plot_clv_segments_enhanced(clv_summary):
    """
    Enhanced segment visualization with multiple perspectives
    """
    fig = plt.figure(figsize=(18, 10))
    gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)
    
    # Color scheme
    colors = {'Low Value': '#ff9999', 'Medium Value': '#ffcc99', 'High Value': '#99ff99'}
    
    # 1. Segment Distribution (Pie)
    ax1 = fig.add_subplot(gs[0, 0])
    segment_counts = clv_summary['clv_segment'].value_counts()
    ax1.pie(segment_counts, labels=segment_counts.index, autopct='%1.1f%%',
            colors=[colors[seg] for seg in segment_counts.index],
            startangle=90, textprops={'fontsize': 11, 'fontweight': 'bold'})
    ax1.set_title('Customer Distribution by Segment', fontsize=13, fontweight='bold', pad=15)
    
    # 2. Average CLV by Segment (Bar)
    ax2 = fig.add_subplot(gs[0, 1])
    avg_clv = clv_summary.groupby('clv_segment')['clv'].mean().sort_values()
    bars = ax2.barh(avg_clv.index, avg_clv.values, 
                    color=[colors[seg] for seg in avg_clv.index],
                    edgecolor='black', linewidth=2)
    ax2.set_xlabel('Average CLV (£)', fontsize=12, fontweight='bold')
    ax2.set_title('Average CLV by Segment', fontsize=13, fontweight='bold', pad=15)
    ax2.grid(True, alpha=0.3, axis='x')
    
    for bar, val in zip(bars, avg_clv.values):
        ax2.text(val, bar.get_y() + bar.get_height()/2, 
                f' £{val:,.0f}', 
                va='center', fontsize=10, fontweight='bold')
    
    # 3. Total Revenue by Segment (Bar)
    ax3 = fig.add_subplot(gs[0, 2])
    total_clv = clv_summary.groupby('clv_segment')['clv'].sum().sort_values()
    bars = ax3.barh(total_clv.index, total_clv.values,
                    color=[colors[seg] for seg in total_clv.index],
                    edgecolor='black', linewidth=2)
    ax3.set_xlabel('Total Expected Revenue (£)', fontsize=12, fontweight='bold')
    ax3.set_title('Total Revenue by Segment', fontsize=13, fontweight='bold', pad=15)
    ax3.grid(True, alpha=0.3, axis='x')
    
    for bar, val in zip(bars, total_clv.values):
        ax3.text(val, bar.get_y() + bar.get_height()/2,
                f' £{val:,.0f}',
                va='center', fontsize=10, fontweight='bold')
    
    # 4. Frequency Distribution by Segment (Violin)
    ax4 = fig.add_subplot(gs[1, 0])
    segments_list = ['Low Value', 'Medium Value', 'High Value']
    data_to_plot = [clv_summary[clv_summary['clv_segment']==seg]['frequency'].values 
                    for seg in segments_list]
    
    parts = ax4.violinplot(data_to_plot, positions=range(len(segments_list)), 
                          showmeans=True, showmedians=True)
    
    for i, pc in enumerate(parts['bodies']):
        pc.set_facecolor(colors[segments_list[i]])
        pc.set_alpha(0.7)
    
    ax4.set_xticks(range(len(segments_list)))
    ax4.set_xticklabels(segments_list)
    ax4.set_ylabel('Purchase Frequency', fontsize=12, fontweight='bold')
    ax4.set_title('Frequency Distribution by Segment', fontsize=13, fontweight='bold', pad=15)
    ax4.grid(True, alpha=0.3, axis='y')
    
    # 5. Recency Distribution by Segment (Violin)
    ax5 = fig.add_subplot(gs[1, 1])
    data_to_plot = [clv_summary[clv_summary['clv_segment']==seg]['recency'].values 
                    for seg in segments_list]
    
    parts = ax5.violinplot(data_to_plot, positions=range(len(segments_list)),
                          showmeans=True, showmedians=True)
    
    for i, pc in enumerate(parts['bodies']):
        pc.set_facecolor(colors[segments_list[i]])
        pc.set_alpha(0.7)
    
    ax5.set_xticks(range(len(segments_list)))
    ax5.set_xticklabels(segments_list)
    ax5.set_ylabel('Recency (Days)', fontsize=12, fontweight='bold')
    ax5.set_title('Recency Distribution by Segment', fontsize=13, fontweight='bold', pad=15)
    ax5.grid(True, alpha=0.3, axis='y')
    
    # 6. Segment Comparison Table
    ax6 = fig.add_subplot(gs[1, 2])
    ax6.axis('off')
    
    segment_stats = clv_summary.groupby('clv_segment').agg({
        'clv': ['count', 'mean', 'sum'],
        'frequency': 'mean',
        'recency': 'mean'
    }).round(1)
    
    segment_stats.columns = ['Count', 'Avg CLV', 'Total CLV', 'Avg Freq', 'Avg Recency']
    
    # Create table
    table_data = []
    for idx in segments_list:
        if idx in segment_stats.index:
            row = segment_stats.loc[idx]
            table_data.append([
                idx,
                f"{row['Count']:.0f}",
                f"£{row['Avg CLV']:.0f}",
                f"£{row['Total CLV']:,.0f}",
                f"{row['Avg Freq']:.1f}",
                f"{row['Avg Recency']:.0f}"
            ])
    
    table = ax6.table(cellText=table_data,
                     colLabels=['Segment', 'Count', 'Avg CLV', 'Total CLV', 'Avg Freq', 'Avg Recency'],
                     cellLoc='center',
                     loc='center',
                     bbox=[0, 0, 1, 1])
    
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 2)
    
    # Style table
    for i in range(len(segments_list) + 1):
        for j in range(6):
            cell = table[(i, j)]
            if i == 0:
                cell.set_facecolor('#4CAF50')
                cell.set_text_props(weight='bold', color='white')
            else:
                seg_name = segments_list[i-1]
                cell.set_facecolor(colors[seg_name])
                cell.set_alpha(0.3)
    
    ax6.set_title('Segment Summary Statistics', fontsize=13, fontweight='bold', pad=15)
    
    return fig


def plot_roi_analysis_enhanced(roi_summary):
    """
    Enhanced ROI visualization with business metrics
    """
    fig, axes = plt.subplots(2, 2, figsize=(16, 12))
    
    segments = roi_summary.index.tolist()
    colors_map = {'Low Value': '#ff9999', 'Medium Value': '#ffcc99', 'High Value': '#99ff99'}
    colors = [colors_map.get(seg, 'gray') for seg in segments]
    
    # 1. Expected Profit by Segment
    bars = axes[0, 0].bar(segments, roi_summary['expected_profit'], 
                          color=colors, edgecolor='black', linewidth=2)
    axes[0, 0].set_ylabel('Expected Profit (£)', fontsize=12, fontweight='bold')
    axes[0, 0].set_title('Expected Profit by Customer Segment', fontsize=14, fontweight='bold', pad=15)
    axes[0, 0].grid(True, alpha=0.3, axis='y')
    axes[0, 0].axhline(y=0, color='red', linestyle='--', linewidth=2)
    
    for bar, val in zip(bars, roi_summary['expected_profit']):
        axes[0, 0].text(bar.get_x() + bar.get_width()/2, val,
                       f'£{val:,.0f}',
                       ha='center', va='bottom' if val > 0 else 'top',
                       fontsize=11, fontweight='bold')
    
    # 2. CLV vs Conversion Rate
    scatter = axes[0, 1].scatter(roi_summary['conversion_prob'], 
                                roi_summary['clv'],
                                s=500, c=colors, edgecolors='black', linewidth=2, alpha=0.7)
    
    for i, seg in enumerate(segments):
        axes[0, 1].annotate(seg, 
                           (roi_summary.loc[seg, 'conversion_prob'], 
                            roi_summary.loc[seg, 'clv']),
                           fontsize=11, fontweight='bold', ha='center')
    
    axes[0, 1].set_xlabel('Conversion Probability', fontsize=12, fontweight='bold')
    axes[0, 1].set_ylabel('Average CLV (£)', fontsize=12, fontweight='bold')
    axes[0, 1].set_title('CLV vs Retention Probability', fontsize=14, fontweight='bold', pad=15)
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. ROI Breakdown
    x = np.arange(len(segments))
    width = 0.35
    
    bars1 = axes[1, 0].bar(x - width/2, roi_summary['clv'] * roi_summary['conversion_prob'], 
                          width, label='Expected Revenue', color='lightgreen', edgecolor='black', linewidth=1.5)
    bars2 = axes[1, 0].bar(x + width/2, [10] * len(segments),  # retention cost
                          width, label='Retention Cost', color='coral', edgecolor='black', linewidth=1.5)
    
    axes[1, 0].set_ylabel('Amount (£)', fontsize=12, fontweight='bold')
    axes[1, 0].set_title('Revenue vs Cost by Segment', fontsize=14, fontweight='bold', pad=15)
    axes[1, 0].set_xticks(x)
    axes[1, 0].set_xticklabels(segments)
    axes[1, 0].legend(fontsize=11)
    axes[1, 0].grid(True, alpha=0.3, axis='y')
    
    # 4. Budget Allocation Recommendation
    if 'recommended_budget_share' in roi_summary.columns:
        budget_shares = roi_summary['recommended_budget_share'] * 100
        
        wedges, texts, autotexts = axes[1, 1].pie(budget_shares, 
                                                   labels=segments,
                                                   autopct='%1.1f%%',
                                                   colors=colors,
                                                   startangle=90,
                                                   textprops={'fontsize': 11, 'fontweight': 'bold'})
        
        axes[1, 1].set_title('Recommended Budget Allocation', fontsize=14, fontweight='bold', pad=15)
    else:
        axes[1, 1].text(0.5, 0.5, 'Budget allocation\ndata not available',
                       ha='center', va='center', fontsize=12)
        axes[1, 1].axis('off')
    
    plt.tight_layout()
    return fig


