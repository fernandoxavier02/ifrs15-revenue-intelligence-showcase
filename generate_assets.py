"""
Generate professional mockup images for the IFRS 15 showcase.
No real system deployment needed — these are synthetic visualizations.
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
import numpy as np
from datetime import datetime

plt.rcParams['font.family'] = 'sans-serif'
plt.rcParams['font.sans-serif'] = ['Arial', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

OUTPUT_DIR = "D:/ifrs15-revenue-intelligence-showcase/assets"

def save(fig, name, subfolder="screenshots"):
    path = f"{OUTPUT_DIR}/{subfolder}/{name}"
    fig.savefig(path, dpi=180, bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.close(fig)
    print(f"[ASSET] {path}")

# ============================================================
# 1. Revenue Waterfall Chart
# ============================================================
def generate_revenue_waterfall():
    months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
    recognized = [10267, 10267, 10267, 10267, 10267, 10267, 10267, 10267, 10267, 10267, 10267, 10267]
    deferred = [109733, 99466, 89199, 78932, 68665, 58398, 48131, 37864, 27597, 17330, 7063, 0]
    
    fig, ax = plt.subplots(figsize=(14, 7))
    x = np.arange(len(months))
    width = 0.6
    
    bars1 = ax.bar(x, recognized, width, label='Recognized', color='#2E7D32', edgecolor='white', linewidth=0.5)
    bars2 = ax.bar(x, deferred, width, bottom=recognized, label='Deferred', color='#1976D2', edgecolor='white', linewidth=0.5, alpha=0.85)
    
    ax.set_xlabel('Month', fontsize=12, fontweight='bold', color='#333')
    ax.set_ylabel('Amount (BRL)', fontsize=12, fontweight='bold', color='#333')
    ax.set_title('IFRS 15 Revenue Waterfall — Contract CTR-2026-00001\nEmpresa Ficticia S.A. | Total: R$ 120,000.00', fontsize=14, fontweight='bold', color='#1a1a1a', pad=20)
    ax.set_xticks(x)
    ax.set_xticklabels(months, fontsize=10)
    ax.legend(loc='upper right', frameon=True, fancybox=True, shadow=True)
    ax.set_ylim(0, 130000)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R$ {x/1000:.0f}k'))
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    
    # Add total labels on top
    for i, (r, d) in enumerate(zip(recognized, deferred)):
        total = r + d
        if i == 0:
            ax.text(i, total + 2000, f'R$ {total:,.0f}', ha='center', fontsize=8, color='#555')
        elif i == len(months) - 1:
            ax.text(i, total + 2000, f'R$ {total:,.0f}', ha='center', fontsize=8, color='#555')
    
    plt.tight_layout()
    save(fig, '01-revenue-waterfall.png')

# ============================================================
# 2. SSP Allocation Donut Chart
# ============================================================
def generate_ssp_allocation():
    fig, ax = plt.subplots(figsize=(10, 7))
    
    labels = ['Licenca SaaS Anual\nR$ 96,000.00 (80%)', 'Implementacao\nR$ 24,000.00 (20%)']
    sizes = [96000, 24000]
    colors = ['#2E7D32', '#FF9800']
    explode = (0.02, 0.02)
    
    wedges, texts, autotexts = ax.pie(sizes, explode=explode, labels=labels, colors=colors,
                                       autopct='', startangle=90, pctdistance=0.75,
                                       wedgeprops=dict(width=0.5, edgecolor='white', linewidth=2))
    
    for text in texts:
        text.set_fontsize(10)
        text.set_color('#333')
    
    ax.text(0, 0, 'SSP\nAllocation', ha='center', va='center', fontsize=14, fontweight='bold', color='#1a1a1a')
    ax.set_title('Transaction Price Allocation — IFRS 15 Step 4\nContract: CTR-2026-00001 | Total: R$ 120,000.00', fontsize=13, fontweight='bold', color='#1a1a1a', pad=20)
    
    # Summary box
    summary_text = (
        "Standalone Selling Prices:\n"
        "  Licenca SSP: R$ 100,000.00\n"
        "  Implementacao SSP: R$ 25,000.00\n"
        "  Total SSP: R$ 125,000.00\n\n"
        "Allocation Ratio:\n"
        "  Licenca: 100/125 = 80%\n"
        "  Implementacao: 25/125 = 20%"
    )
    ax.text(1.35, 0.2, summary_text, transform=ax.transAxes, fontsize=9,
            verticalalignment='center', bbox=dict(boxstyle='round', facecolor='#f5f5f5', edgecolor='#ddd', pad=1))
    
    plt.tight_layout()
    save(fig, '02-ssp-allocation.png')

# ============================================================
# 3. Contract Dashboard KPI Cards
# ============================================================
def generate_contract_dashboard():
    fig = plt.figure(figsize=(14, 9))
    fig.patch.set_facecolor('#f8f9fa')
    
    # Title bar
    ax_title = fig.add_axes([0, 0.92, 1, 0.08])
    ax_title.set_facecolor('#1a237e')
    ax_title.text(0.5, 0.5, 'IFRS 15 Revenue Intelligence Dashboard', fontsize=18, fontweight='bold',
                  color='white', ha='center', va='center')
    ax_title.set_xticks([])
    ax_title.set_yticks([])
    ax_title.spines[:].set_visible(False)
    
    # KPI Cards
    kpi_data = [
        ('Total Contracts', '142', '+12% vs last month', '#1565C0'),
        ('Active POBs', '387', '+8% vs last month', '#2E7D32'),
        ('Revenue Recognized (YTD)', 'R$ 4.2M', '+23% vs last year', '#6A1B9A'),
        ('Deferred Revenue', 'R$ 890K', '-5% vs last month', '#E65100'),
    ]
    
    for i, (label, value, delta, color) in enumerate(kpi_data):
        ax = fig.add_axes([0.03 + i*0.24, 0.72, 0.22, 0.17])
        ax.set_facecolor('white')
        rect = FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.02", 
                               facecolor='white', edgecolor=color, linewidth=3, transform=ax.transAxes)
        ax.add_patch(rect)
        ax.text(0.5, 0.65, value, fontsize=22, fontweight='bold', color=color, ha='center', va='center', transform=ax.transAxes)
        ax.text(0.5, 0.35, label, fontsize=10, color='#555', ha='center', va='center', transform=ax.transAxes)
        ax.text(0.5, 0.12, delta, fontsize=9, color='#2E7D32' if '+' in delta else '#C62828', ha='center', va='center', transform=ax.transAxes)
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines[:].set_visible(False)
    
    # Recent Contracts Table
    ax_table = fig.add_axes([0.03, 0.35, 0.54, 0.32])
    ax_table.set_facecolor('white')
    rect = FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.01", 
                           facecolor='white', edgecolor='#ddd', linewidth=1, transform=ax_table.transAxes)
    ax_table.add_patch(rect)
    ax_table.text(0.02, 0.92, 'Recent Contracts', fontsize=12, fontweight='bold', color='#1a1a1a', transform=ax_table.transAxes)
    
    table_data = [
        ['Contract', 'Customer', 'Price', 'Status', 'Recognized'],
        ['CTR-2026-00142', 'Ficticia S.A.', 'R$ 120,000', 'Active', 'R$ 24,000'],
        ['CTR-2026-00141', 'Exemplo Ltda.', 'R$ 36,000', 'Active', 'R$ 4,000'],
        ['CTR-2026-00140', 'Demo Corp', 'R$ 240,000', 'Draft', '-'],
        ['CTR-2026-00139', 'Test Holdings', 'R$ 18,000', 'Completed', 'R$ 18,000'],
    ]
    
    y_pos = 0.75
    for row_idx, row in enumerate(table_data):
        for col_idx, cell in enumerate(row):
            x_pos = 0.02 + col_idx * 0.19
            weight = 'bold' if row_idx == 0 else 'normal'
            color = '#666' if row_idx == 0 else '#333'
            ax_table.text(x_pos, y_pos, cell, fontsize=9, fontweight=weight, color=color, transform=ax_table.transAxes)
        y_pos -= 0.18
    
    ax_table.set_xlim(0, 1)
    ax_table.set_ylim(0, 1)
    ax_table.set_xticks([])
    ax_table.set_yticks([])
    ax_table.spines[:].set_visible(False)
    
    # Mini waterfall preview
    ax_chart = fig.add_axes([0.61, 0.35, 0.36, 0.32])
    ax_chart.set_facecolor('white')
    rect = FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.01", 
                           facecolor='white', edgecolor='#ddd', linewidth=1, transform=ax_chart.transAxes)
    ax_chart.add_patch(rect)
    ax_chart.text(0.05, 0.92, 'Monthly Recognition Trend', fontsize=11, fontweight='bold', color='#1a1a1a', transform=ax_chart.transAxes)
    
    mini_months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
    mini_values = [142000, 156000, 168000, 175000, 189000, 210000]
    ax_chart.bar(mini_months, mini_values, color='#1565C0', edgecolor='white', linewidth=0.5)
    ax_chart.set_ylim(0, 250000)
    ax_chart.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'R${x/1000:.0f}k'))
    ax_chart.tick_params(axis='both', which='major', labelsize=8)
    ax_chart.spines['top'].set_visible(False)
    ax_chart.spines['right'].set_visible(False)
    
    # Footer
    ax_footer = fig.add_axes([0, 0, 1, 0.05])
    ax_footer.set_facecolor('#1a237e')
    ax_footer.text(0.5, 0.5, 'IFRS 15 Revenue Intelligence v2.4.1 | Last updated: 2026-06-04 14:30 UTC | User: controller@empresa.ficticia',
                   fontsize=9, color='white', ha='center', va='center')
    ax_footer.set_xticks([])
    ax_footer.set_yticks([])
    ax_footer.spines[:].set_visible(False)
    
    save(fig, '03-contract-dashboard.png')

# ============================================================
# 4. AI Report Query Interface
# ============================================================
def generate_ai_report_query():
    fig = plt.figure(figsize=(12, 8))
    fig.patch.set_facecolor('#f0f2f5')
    
    # Main panel
    ax = fig.add_axes([0.05, 0.1, 0.9, 0.85])
    ax.set_facecolor('white')
    rect = FancyBboxPatch((0, 0), 1, 1, boxstyle="round,pad=0.01", 
                           facecolor='white', edgecolor='#ccc', linewidth=1, transform=ax.transAxes)
    ax.add_patch(rect)
    
    # Header
    ax.text(0.05, 0.95, 'AI-Powered Reports', fontsize=16, fontweight='bold', color='#1a237e', transform=ax.transAxes)
    ax.text(0.05, 0.88, 'Natural Language Query Engine', fontsize=10, color='#666', transform=ax.transAxes)
    
    # Query bubble
    query_rect = FancyBboxPatch((0.05, 0.72), 0.6, 0.1, boxstyle="round,pad=0.02", 
                                 facecolor='#E3F2FD', edgecolor='#1976D2', linewidth=1.5, transform=ax.transAxes)
    ax.add_patch(query_rect)
    ax.text(0.07, 0.77, '"Mostre a receita diferida por cliente nos ultimos 6 meses,\nfiltrando apenas contratos com valor superior a R$ 50.000"',
            fontsize=10, color='#1565C0', transform=ax.transAxes, va='center')
    
    # AI badge
    ai_rect = FancyBboxPatch((0.68, 0.74), 0.12, 0.06, boxstyle="round,pad=0.02", 
                              facecolor='#1a237e', edgecolor='none', transform=ax.transAxes)
    ax.add_patch(ai_rect)
    ax.text(0.74, 0.77, 'GPT-4o', fontsize=9, fontweight='bold', color='white', ha='center', va='center', transform=ax.transAxes)
    
    # Result area
    result_rect = FancyBboxPatch((0.05, 0.1), 0.9, 0.55, boxstyle="round,pad=0.01", 
                                  facecolor='#fafafa', edgecolor='#e0e0e0', linewidth=1, transform=ax.transAxes)
    ax.add_patch(result_rect)
    ax.text(0.07, 0.62, 'Generated SQL (validated):', fontsize=9, fontweight='bold', color='#555', transform=ax.transAxes)
    
    sql_text = (
        "SELECT c.customer_name,\n"
        "       SUM(rs.deferred_amount) AS deferred_revenue,\n"
        "       COUNT(DISTINCT c.id) AS contract_count\n"
        "FROM contracts c\n"
        "JOIN revenue_schedules rs ON rs.contract_id = c.id\n"
        "WHERE rs.period >= '2025-12-01'\n"
        "  AND c.transaction_price > 50000\n"
        "GROUP BY c.customer_name\n"
        "ORDER BY deferred_revenue DESC;"
    )
    ax.text(0.07, 0.48, sql_text, fontsize=8, color='#2E7D32', family='monospace', transform=ax.transAxes, va='center')
    
    # Result table preview
    ax.text(0.07, 0.25, 'Results (preview):', fontsize=9, fontweight='bold', color='#555', transform=ax.transAxes)
    result_rows = [
        'Customer                    | Deferred Revenue | Contracts',
        '---------------------------|------------------|----------',
        'Empresa Ficticia S.A.       | R$ 456,000.00    | 4',
        'Educacao Exemplo Ltda.      | R$ 189,000.00    | 6',
        'Demo Corp Holdings          | R$ 98,500.00     | 2',
    ]
    y = 0.18
    for row in result_rows:
        color = '#666' if '---' in row or 'Customer' in row else '#333'
        weight = 'bold' if 'Customer' in row else 'normal'
        ax.text(0.07, y, row, fontsize=8, fontweight=weight, color=color, family='monospace', transform=ax.transAxes)
        y -= 0.05
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines[:].set_visible(False)
    
    save(fig, '04-ai-report-query.png')

# ============================================================
# 5. Architecture Diagram
# ============================================================
def generate_architecture_diagram():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 10)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.patch.set_facecolor('white')
    
    def draw_box(x, y, w, h, color, text, subtext="", text_color='white'):
        rect = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05", 
                               facecolor=color, edgecolor='white', linewidth=2)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2 + 0.15, text, fontsize=9, fontweight='bold', 
                color=text_color, ha='center', va='center')
        if subtext:
            ax.text(x + w/2, y + h/2 - 0.25, subtext, fontsize=7, 
                    color=text_color, ha='center', va='center', alpha=0.9)
    
    def draw_arrow(x1, y1, x2, y2, color='#888'):
        ax.annotate('', xy=(x2, y2), xytext=(x1, y1),
                    arrowprops=dict(arrowstyle='->', color=color, lw=1.5))
    
    # Title
    ax.text(7, 9.6, 'IFRS 15 Revenue Intelligence — Architecture Overview', 
            fontsize=14, fontweight='bold', color='#1a1a1a', ha='center')
    
    # Client Layer
    ax.text(0.5, 8.8, 'CLIENT LAYER', fontsize=10, fontweight='bold', color='#555')
    draw_box(1, 8.0, 2.5, 0.6, '#1565C0', 'Angular 17', 'Web App')
    draw_box(4, 8.0, 2.5, 0.6, '#1565C0', 'API Clients', 'REST / JSON')
    draw_box(7, 8.0, 2.5, 0.6, '#1565C0', 'Excel Import', 'Bulk Ops')
    draw_box(10, 8.0, 2.5, 0.6, '#1565C0', 'Mobile (Future)', 'PWA')
    
    # API Gateway
    draw_box(4, 6.8, 6, 0.6, '#6A1B9A', 'API Gateway / WAF', 'Rate Limiting · SSL · CORS')
    
    draw_arrow(2.25, 8.0, 5.5, 7.4)
    draw_arrow(5.25, 8.0, 6, 7.4)
    draw_arrow(8.25, 8.0, 8, 7.4)
    draw_arrow(11.25, 8.0, 9.5, 7.4)
    
    # Application Layer
    ax.text(0.5, 6.3, 'APPLICATION LAYER', fontsize=10, fontweight='bold', color='#555')
    draw_box(1, 4.8, 2.8, 1.2, '#2E7D32', 'Auth Module', 'OIDC · JWT · RBAC')
    draw_box(4.2, 4.8, 2.8, 1.2, '#2E7D32', 'Contracts', 'IFRS 15.9 Validation')
    draw_box(7.4, 4.8, 2.8, 1.2, '#2E7D32', 'Revenue Engine', '5-Step Model')
    draw_box(10.6, 4.8, 2.4, 1.2, '#2E7D32', 'AI Reports', 'NLP → SQL')
    
    draw_arrow(7, 6.8, 5.5, 6.0)
    draw_arrow(7, 6.8, 8.5, 6.0)
    
    # Data Layer
    ax.text(0.5, 4.3, 'DATA LAYER', fontsize=10, fontweight='bold', color='#555')
    draw_box(1, 2.8, 3.5, 1.2, '#E65100', 'PostgreSQL 15+', 'RLS · Multi-tenant')
    draw_box(5, 2.8, 3.5, 1.2, '#E65100', 'Audit Log', 'Append-only · Immutable')
    draw_box(9, 2.8, 3.5, 1.2, '#E65100', 'SSP Prices', 'Versioned History')
    
    draw_arrow(2.4, 4.8, 2.75, 4.0)
    draw_arrow(5.6, 4.8, 4.5, 4.0)
    draw_arrow(8.8, 4.8, 7.5, 4.0)
    draw_arrow(11.8, 4.8, 10.5, 4.0)
    
    # Observability
    ax.text(0.5, 2.3, 'OBSERVABILITY', fontsize=10, fontweight='bold', color='#555')
    draw_box(2, 1.2, 3, 0.8, '#455A64', 'Prometheus', 'Metrics')
    draw_box(5.5, 1.2, 3, 0.8, '#455A64', 'Jaeger', 'Distributed Traces')
    draw_box(9, 1.2, 3, 0.8, '#455A64', 'Pino', 'Structured Logs')
    
    draw_arrow(2.75, 2.8, 3.5, 2.0)
    draw_arrow(6.75, 2.8, 7, 2.0)
    draw_arrow(10.75, 2.8, 10.5, 2.0)
    
    save(fig, '05-architecture-diagram.png', subfolder='diagrams')

# ============================================================
# 6. Audit Trail Visualization
# ============================================================
def generate_audit_trail():
    fig, ax = plt.subplots(figsize=(13, 7))
    ax.set_facecolor('#fafafa')
    
    events = [
        ('2026-01-15 09:23', 'controller.silva', 'CREATE', 'Contract CTR-2026-00001 created', '#2E7D32'),
        ('2026-01-15 09:24', 'controller.silva', 'UPDATE', 'POB #1 allocated price set to R$ 96,000.00', '#1976D2'),
        ('2026-01-15 09:25', 'system.engine', 'CALCULATE', 'Revenue schedule generated (12 months)', '#6A1B9A'),
        ('2026-01-15 14:10', 'auditor.martins', 'REVIEW', 'Contract validated for IFRS 15.9 compliance', '#FF9800'),
        ('2026-02-01 00:05', 'system.cron', 'RECOGNIZE', 'Month 1 revenue recognized: R$ 10,267.00', '#2E7D32'),
        ('2026-03-01 00:05', 'system.cron', 'RECOGNIZE', 'Month 2 revenue recognized: R$ 10,267.00', '#2E7D32'),
        ('2026-03-15 11:30', 'controller.silva', 'MODIFY', 'Contract modified: price increased by R$ 12,000.00', '#C62828'),
        ('2026-03-15 11:31', 'system.engine', 'RECALC', 'Cumulative catch-up adjustment: R$ 9,600.00', '#6A1B9A'),
    ]
    
    ax.set_xlim(0, 13)
    ax.set_ylim(0, len(events) + 1)
    ax.invert_yaxis()
    ax.axis('off')
    
    # Header
    ax.text(6.5, 0.3, 'Audit Trail — Contract CTR-2026-00001', fontsize=14, fontweight='bold', 
            color='#1a1a1a', ha='center')
    ax.text(6.5, 0.8, 'Immutable event log with hash chain verification', fontsize=9, 
            color='#666', ha='center')
    
    y = 1.5
    for ts, user, action, desc, color in events:
        # Timeline dot
        circle = plt.Circle((1, y), 0.15, color=color, zorder=5)
        ax.add_patch(circle)
        
        # Time
        ax.text(2, y, ts, fontsize=8, color='#555', va='center')
        
        # User
        ax.text(4.2, y, user, fontsize=8, color='#333', va='center', family='monospace')
        
        # Action badge
        rect = FancyBboxPatch((5.8, y-0.18), 1.4, 0.36, boxstyle="round,pad=0.02", 
                               facecolor=color, edgecolor='none', alpha=0.15)
        ax.add_patch(rect)
        ax.text(6.5, y, action, fontsize=8, fontweight='bold', color=color, ha='center', va='center')
        
        # Description
        ax.text(7.6, y, desc, fontsize=8, color='#333', va='center')
        
        # Timeline line
        if y < len(events) + 0.5:
            ax.plot([1, 1], [y, y+1], color='#ddd', linewidth=2, zorder=1)
        
        y += 1
    
    # Footer
    ax.text(6.5, y + 0.3, 'Hash Chain: SHA-256(prev_hash + event_data) | Retention: 7 years | SOC 2 Type II Compliant',
            fontsize=8, color='#888', ha='center', style='italic')
    
    save(fig, '06-audit-trail.png')

# ============================================================
# Main
# ============================================================
if __name__ == "__main__":
    print("[INFO] Generating IFRS 15 showcase assets...")
    generate_revenue_waterfall()
    generate_ssp_allocation()
    generate_contract_dashboard()
    generate_ai_report_query()
    generate_architecture_diagram()
    generate_audit_trail()
    print("[INFO] All assets generated successfully!")
