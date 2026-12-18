# pages/discounts.py — Diagnose: "How do discounts affect profit?"
# Squiggle level 3: one level DOWN from the products page — from sub-categories
# to single order lines, split into discounted and full-price
import streamlit as st
from utils import load_data, kpis

df = load_data()
period = f"{df['order_year'].min()}–{df['order_year'].max()}"

is_discounted = df['discount'] > 0
discounted, full_price = kpis(df[is_discounted]), kpis(df[~is_discounted])

share_discounted = discounted['sales'] / df['sales'].sum()
margin_gap = (discounted['margin'] - full_price['margin']) * 100     # percentage points
loss_lines = int((df['profit'] < 0).sum())

st.title('How do discounts affect profit?')
st.caption(f'All Superstore order lines, {period}. '
           'An order line is one product within an order.')

# KPI band — the page's question in three numbers
c1, c2, c3 = st.columns(3)
c1.metric('Share of sales sold at a discount', f'{share_discounted:.1%}',
          border=True, height='stretch')
# blue = good, orange = needs attention (CVD-safe, as on the other pages)
c2.metric('Margin on discounted lines', f"{discounted['margin']:.1%}",
          f'{margin_gap:+.1f} pts vs full price',
          delta_color='blue' if margin_gap >= 0 else 'orange',
          border=True, height='stretch')
c3.metric('Loss-making order lines', f'{loss_lines:,} of {len(df):,}',
          border=True, height='stretch')
