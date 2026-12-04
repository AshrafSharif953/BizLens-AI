"""English and Arabic strings, number formatting and answer/insight rendering."""
from __future__ import annotations

import math

EN = {
    "app_name": "Rasdix | رصدكس", "tagline": "See Your Business Clearly",
    "nav_home": "Home", "nav_upload": "Upload", "nav_preview": "Data Preview", "nav_cleaning": "Data Cleaning",
    "nav_overview": "Overview", "nav_sales": "Sales Analytics", "nav_products": "Product Analytics",
      "sim_title": "Price simulator", "sim_product": "Product", "sim_change": "Change price by %", "sim_text": "Estimated sales volume change: {vol}%. Revenue change: {rev}. Profit change: {prof}.", "sim_note": "Rough estimate: assumes a 1% price rise loses about 1% of volume.",
    "due_title": "Customers due to come back", "due_sub": "Their usual gap between orders has passed. A good time for a WhatsApp nudge.", "due_none": "No customer is due right now.",
    "cash_zero": "Fixed costs are 0, so this looks better than reality. Enter rent and salaries.",
    "c_usual_gap_days": "Usual gap (days)", "c_days_since": "Days since last order",
    "nav_shop": "Shop tools", "shop_title": "Shop tools", "shop_intro": "Daily summary, monthly goal, cash outlook and stock hints. Works offline.",
    "wa_title": "Daily summary for WhatsApp", "wa_sub": "Copy and paste it to your group. Nothing is sent automatically.",
    "goal_title": "Monthly goal", "goal_input": "This month's sales target", "goal_text": "So far {got} ({pct}% of target). At this pace you finish near {pace}. {left} days left, you need {need} per day.",
    "cash_title": "Next 30 days (cash outlook)", "cash_fixed": "Fixed monthly costs (rent, salaries)", "cash_text": "Expected result after fixed costs: {exp}. Likely range: {lo} to {hi}.",
    "cash_note": "A simple estimate from the last 30 days, not a promise.", "stock_title": "Stock hints", "stock_note": "Slow = not sold for 30+ days. Fast = sells much faster than most. Reorder = one week of cover for fast products.",
    "days_title": "Best days of the week", "flag_slow": "Slow", "flag_fast": "Fast", "flag_normal": "Normal",
    "c_sold_recent": "Sold (30d)", "c_days_since_sale": "Days since last sale", "c_flag": "Status", "c_reorder_7d": "Reorder (7 days)",
    "nav_customers": "Customers (loyal vs leaving)", "nav_assistant": "Ask about your store", "nav_reports": "Reports", "nav_settings": "Settings",
    "nav_insights": "What changed and what is next",
    "language": "Language", "theme_dark": "Dark mode", "currency": "Currency label", "currency_help": "Shown next to money values, for example EGP or $.",
    "hero_sub": "Turn raw sales files into clear answers and decisions. Free, open source, and private by default.",
    "start": "Start analysis", "try_sample": "Try the demo data", "go_upload": "Upload my file",
    "home_cap1_t": "Upload and check", "home_cap1_d": "Excel or CSV. Columns, types, gaps and duplicates are found for you.",
    "home_cap2_t": "Clean safely", "home_cap2_d": "See every proposed fix before and after. Your original file is never changed.",
    "home_cap3_t": "Understand", "home_cap3_d": "Sales, profit, products, customers, anomalies and a forecast with an honest uncertainty range.",
    "home_cap4_t": "Ask your data", "home_cap4_d": "Ask in Arabic or English. Answers come from your numbers, with the evidence shown.",
    "home_cap5_t": "Report", "home_cap5_d": "One click to a PDF, Excel or CSV you can share.",
    "home_privacy": "Your file stays in this session on your machine. Nothing is sent to an outside service unless you turn it on yourself.",
    "upload_title": "Upload your data", "upload_help": "XLSX or CSV, up to {mb} MB. One or several files.",
    "upload_drop": "Drop files here or browse", "sheet_pick": "Worksheet", "file_loaded": "Loaded {name}: {rows} rows, {cols} columns.",
    "demo_loaded": "Demo data loaded.", "demo_store": "Demo online store (6,000 rows)", "demo_messy": "Messy sample (to try cleaning)",
    "demo_arabic": "Arabic Excel sample",
    "err_unsupported_type": "This file type ({ext}) is not supported. Use XLSX or CSV.", "err_empty_file": "The file is empty.",
    "err_file_too_big": "The file is larger than {mb} MB.", "err_bad_excel": "This Excel file could not be read. It may be damaged or password protected.",
    "err_bad_csv": "This CSV could not be read. Check that it is a plain text file.", "err_too_many_rows": "The file has more than {rows} rows.",
    "err_missing_date": "No date column found. Pick one in the column mapping.", "err_missing_revenue": "No revenue or price column found. Pick one in the column mapping.",
    "merge_files": "Combine files", "merge_note": "Files with matching columns are stacked into one dataset.", "files_in_project": "Files in this project",
    "mapping_title": "Column mapping", "mapping_help": "We matched your columns to the standard fields. Fix any that look wrong.", "not_mapped": "(not in my file)",
    "f_date": "Date", "f_order_id": "Order ID", "f_product": "Product", "f_category": "Category", "f_quantity": "Quantity", "f_price": "Unit price",
    "f_revenue": "Revenue", "f_cost": "Cost", "f_profit": "Profit", "f_customer": "Customer", "f_city": "City", "f_payment": "Payment method", "f_status": "Status",
    "apply_mapping": "Apply mapping", "needs_data": "Upload a file or load the demo data first.", "go_to_upload": "Go to Upload",
    "preview_title": "Data preview", "rows": "Rows", "columns": "Columns", "date_range": "Date range", "health": "Data health score",
    "health_completeness": "Completeness", "health_uniqueness": "No duplicates", "health_validity": "Valid values", "health_consistency": "Consistent names", "health_richness": "Useful columns",
    "col_types": "Detected columns", "what_we_can": "What this data can answer", "cap_yes": "Available", "cap_no": "Missing",
    "cap_revenue": "Sales", "cap_profit": "Profit (needs cost)", "cap_products": "Products", "cap_customers": "Customers", "cap_cities": "Cities", "cap_payments": "Payment methods",
    "cap_categories": "Categories", "cap_status": "Order status", "cap_dates": "Dates", "cap_orders": "Order IDs",
    "clean_title": "Data cleaning", "clean_intro": "Nothing changes until you apply it. The original data stays untouched and you can go back at any time.",
    "no_issues": "No problems found. The data looks clean.",
    "issue_missing_values": "Missing values", "issue_duplicate_rows": "Duplicate rows", "issue_bad_dates": "Dates that could not be read", "issue_future_dates": "Dates in the future",
    "issue_old_dates": "Dates before 2000", "issue_negative_values": "Negative values", "issue_zero_values": "Zero values", "issue_cost_above_price": "Cost far above the selling price",
    "issue_extreme_values": "Extreme values", "issue_inconsistent_names": "Names written in different ways",
    "issue_count": "{count} found", "issue_review": "Needs your review", "issue_fixable": "Can be fixed",
    "fix_title": "Choose fixes", "fix_dups": "Remove duplicate rows", "fix_dates": "Remove rows with unreadable dates", "fix_norev": "Remove rows with no revenue",
    "fix_names": "Unify names that differ only by case or spaces", "fix_trim": "Trim extra spaces", "fix_neg": "Negative numbers", "fix_neg_none": "Leave as is",
    "fix_neg_abs": "Turn into positive numbers", "fix_neg_drop": "Remove those rows", "fix_fill": "Fill missing text with", "fix_fill_none": "Leave empty",
    "preview_fix": "Preview changes", "apply_fix": "Apply to my analysis", "undo_fix": "Go back to the original data", "before": "Before", "after": "After",
    "rows_before_after": "Rows: {a} before, {b} after.", "fix_applied": "Cleaning applied. Your original file is unchanged.", "fix_reset": "Back to the original data.",
    "log": "What was changed", "download_clean": "Download cleaned CSV",
    "overview_title": "Overview", "filters": "Filters", "period": "Period", "all_products": "Products", "all_cities": "Cities", "all_payments": "Payment methods",
    "all_categories": "Categories", "show_cancelled": "Include cancelled orders in charts", "compare_prev": "Compare with the previous period", "kpi_choose": "Indicators to show",
    "reset_filters": "Reset filters", "no_data_filters": "No rows match these filters.",
    "k_revenue": "Total revenue", "k_profit": "Total profit", "k_orders": "Total orders", "k_aov": "Average order value", "k_margin": "Profit margin",
    "k_customers": "Total customers", "k_cancel": "Cancellation rate", "k_growth": "Growth rate", "k_units": "Units sold",
    "growth_note": "Growth compares the selected period with the equal period before it.", "growth_na": "Not enough history", "growth_month_note": "last month vs the month before",
    "profit_na": "Add a cost or profit column to see profit.", "vs_prev": "vs previous period",
    "chart_revenue_trend": "Revenue over time", "chart_profit_trend": "Profit over time", "chart_top_products": "Top products by revenue", "chart_by_city": "Revenue by city",
    "chart_by_payment": "Revenue by payment method", "chart_by_category": "Revenue by category", "chart_weekday": "Revenue by weekday", "weekdays": "Mon,Tue,Wed,Thu,Fri,Sat,Sun",
    "chart_orders_trend": "Orders over time", "chart_aov_trend": "Average order value over time", "prev_period": "Previous period",
    "sales_title": "Sales analytics", "compare_two": "Compare two periods", "period_a": "Period A", "period_b": "Period B", "change": "Change",
    "cancel_by_payment": "Cancellation rate by payment method", "cancel_by_city": "Cancellation rate by city", "city_month_heat": "Revenue by city and month",
    "auto_chart": "Auto chart builder", "auto_chart_help": "Pick any two columns. We choose the chart type.", "x_axis": "Group or date column", "y_axis": "Value column",
    "products_title": "Product analytics", "top_by_revenue": "Top by revenue", "top_by_profit": "Top by profit", "weakest": "Weakest performers", "low_margin": "Low margin products",
    "losing_money": "Products losing money", "declining": "Products with falling sales", "decl_note": "Last third of the period compared with the third before it.",
    "price_vs_cost": "Selling price vs cost", "abc": "Which products carry the business (ABC)", "abc_note": "A = products that make the first 80% of revenue. B = next 15%. C = the rest.",
    "compare_products": "Compare products", "compare_pick": "Pick two", "cat_title": "Category analysis", "none_found": "Nothing found.",
    "c_product": "Product", "c_category": "Category", "c_revenue": "Revenue", "c_profit": "Profit", "c_orders": "Orders", "c_quantity": "Units", "c_margin": "Margin %", "c_avg_price": "Avg price",
    "c_avg_cost": "Avg cost", "c_change": "Change %", "c_city": "City", "c_customers": "Customers", "c_customer": "Customer", "c_avg_order": "Avg order", "c_first": "First order", "c_last": "Last order",
    "c_recency": "Days since last order", "c_frequency": "Orders", "c_monetary": "Spend", "c_segment": "Segment", "c_reason": "Reason", "c_value": "Value", "c_name": "Name", "c_impact": "Revenue change",
    "c_period": "Period", "c_forecast": "Forecast", "c_lower": "Low", "c_upper": "High", "c_when": "When", "c_kind": "Type", "c_expected": "Expected", "c_severity": "Severity", "c_subject": "Subject", "c_month": "Month",
    "reason_losing_money": "Selling below cost", "reason_low_margin": "Thin margin", "reason_declining": "Falling sales",
    "customers_title": "Customer analytics", "cust_total": "Customers", "cust_repeat": "Repeat customers", "cust_repeat_rate": "Repeat rate", "cust_avg": "Average spend", "cust_top10": "Top 10 share of revenue",
    "cust_top": "Top customers", "cust_new_ret": "New vs returning customers", "new": "New", "returning": "Returning", "cust_segments": "Customers by value",
    "seg_high": "High value", "seg_medium": "Medium value", "seg_low": "Low value", "rfm_title": "RFM segments", "rfm_help": "R = how recently, F = how often, M = how much. Scored 1 to 5.",
    "rfm_champions": "Champions", "rfm_loyal": "Loyal", "rfm_new": "New", "rfm_at_risk": "At risk", "rfm_lost": "Lost", "rfm_potential": "Potential",
    "geo_title": "Cities and regions", "no_customer_col": "Add a customer column to unlock customer analysis.", "no_city_col": "Add a city column to unlock the city analysis.",
    "insights_title": "Anomalies and forecast", "anomalies": "Anomalies", "why_flagged": "Why it was flagged", "impact": "Revenue impact", "no_anomalies": "Nothing unusual found.",
    "sev_high": "High", "sev_medium": "Medium", "sev_low": "Low",
    "an_sales_spike": "Revenue spike", "an_sales_drop": "Revenue drop", "an_cancel_spike": "Cancellation spike", "an_big_order": "Unusually large order",
    "an_price_shift": "Price changed a lot", "an_segment_drop": "Segment fell sharply",
    "an_why_sales_spike": "Revenue was {value} against about {expected} expected for this period.", "an_why_sales_drop": "Revenue was {value} against about {expected} expected for this period.",
    "an_why_cancel_spike": "Cancellation rate was {value:.1f}% against a typical {expected:.1f}%.", "an_why_big_order": "Order {subject} totals {value}, the typical order is about {expected}.",
    "an_why_price_shift": "{subject}: median price moved from {expected} to {value} ({score:+.0f}%).", "an_why_segment_drop": "{subject}: {value} last month against a recent average of {expected}.",
    "forecast_title": "Sales forecast", "fc_actual": "Actual", "fc_forecast": "Forecast", "fc_range": "Uncertainty range", "fc_horizon": "Periods to forecast", "fc_freq_D": "days", "fc_freq_W": "weeks", "fc_freq_MS": "months",
    "fc_method": "Method: trend plus weekday or seasonal pattern. Simple on purpose, so you can see how it works.", "fc_accuracy": "Backtest error (MAPE): {mape:.0f}%. Lower is better.",
    "fc_trend": "Trend: {pct:+.1f}% of the average level per period.", "fc_not_enough": "Not enough history to forecast yet. We need at least {n} periods of data.",
    "fc_low_accuracy": "The pattern in this data is noisy. Treat the forecast as a rough guide and read the range, not the line.",
    "fc_short": "The history is short. The range is wide for a reason.", "fc_total": "Expected total for the next {n} {unit}: {mid} (likely between {lo} and {hi}).",
    "assistant_title": "AI business assistant", "assistant_intro": "Ask about your data in Arabic or English. Answers are calculated from your file. If the data cannot answer, I say so.",
    "ask_placeholder": "Ask about your data, for example: what are my top 5 products by profit?", "examples": "Try asking", "ask": "Ask", "evidence": "Where this comes from",
    "ex1": "What is my total profit?", "ex2": "What are the top 5 products by profit?", "ex3": "Compare sales in January and February", "ex4": "Why did sales drop?",
    "ex5": "Which products need review?", "ex6": "Summarize my store's performance", "ex7": "Which city has the highest sales?", "ex8": "Forecast my sales",
    "llm_title": "Optional: connect your own AI model", "llm_off": "Off. Everything runs on your computer.",
    "llm_help": "If you turn this on, only summary numbers (totals and top-10 tables) are sent, never raw rows or customer names. You choose the provider.",
    "llm_enable": "I understand and agree to send summary numbers to this provider", "llm_url": "API base URL (OpenAI compatible)", "llm_model": "Model name", "llm_key": "API key (kept in memory only)",
    "llm_polish": "Rewrite my answers in clearer language", "llm_error": "The model could not be reached: {err}. Showing the local answer.",
    "reports_title": "Reports", "report_intro": "Build a report from the current filters.", "report_lang": "Report language", "report_name": "Business name",
    "report_pii": "Hide customer names in the report (show C-1, C-2...)", "gen_pdf": "Create PDF report", "gen_xlsx": "Create Excel report", "gen_csv": "Create CSV (cleaned data)",
    "dl_pdf": "Download PDF", "dl_xlsx": "Download Excel", "dl_csv": "Download CSV", "creating": "Creating the file...", "report_ready": "Your file is ready.",
    "rep_title": "Business Performance Report", "rep_exec": "Executive summary", "rep_kpis": "Key performance indicators", "rep_sales": "Sales analysis", "rep_profit": "Profit analysis",
    "rep_products": "Best products", "rep_customers": "Customer analysis", "rep_anomalies": "Unusual events", "rep_recs": "Recommendations", "rep_forecast": "Forecast", "rep_generated": "Generated by Rasdix | رصدكس",
    "rep_period": "Period", "rep_note": "All numbers are calculated from the uploaded file. Charts and recommendations are generated automatically and should be reviewed before decisions.",
    "rep_exec_text": "Between {start} and {end}, revenue was {rev} from {orders} orders (average order {aov}).{profit} The best product by revenue was {top}.{cancel}",
    "rep_exec_profit": " Profit was {profit} ({margin:.1f}% margin).", "rep_exec_cancel": " {rate:.1f}% of orders were cancelled.",
    "settings_title": "Settings", "privacy_title": "Privacy and limits", "privacy_text": "Rasdix | رصدكس runs on your own computer. Files are read as data only: no macros or formulas are ever run. Uploaded data lives in memory for this session and is not saved unless you download something. No data is sent anywhere unless you enable the optional AI model above and agree to it. Customer names can be hidden in reports. Limits: files up to {mb} MB, {rows} rows. Forecasts and recommendations are statistical estimates, not guarantees.",
    "clear_data": "Clear all data from this session", "cleared": "Session data cleared.", "about": "Rasdix | رصدكس is free and open source (MIT).",
    "rec_losing": "{n} product(s) sell below cost. The biggest loss is {name} ({loss}). Raise its price, renegotiate cost, or stop selling it.",
    "rec_thin": "{n} product(s) have a margin under 10%. {name} is at {margin:.1f}%. A small price increase would help.",
    "rec_focus": "{a} of {total} products make 80% of revenue. Keep {top} and the other top sellers in stock first.",
    "rec_declining": "{n} product(s) are selling less than before. {name} is down {drop:.0f}%. Check price, stock and promotion.",
    "rec_cancel": "{rate:.1f}% of orders are cancelled. That is high. Look at the reasons and at which payment methods or cities cancel most.",
    "rec_cancel_dim": "{name} has a {rate:.1f}% cancellation rate against {avg:.1f}% overall. Look into it.",
    "rec_concentration": "The top 10 customers bring {share:.0f}% of revenue. Losing one would hurt. Keep them close.",
    "rec_repeat_low": "Only {rate:.0f}% of customers bought more than once. A reason to come back (offers, reminders) would pay off.",
    "rec_at_risk": "{n} good customers have not bought recently, worth {value} so far. Reach out to them.",
    "rec_city_drop": "Revenue in {name} fell {drop:.0f}% against its recent average. Check what changed there.",
    "rec_trend": "Revenue trend is {pct:+.1f}% of the average per period.", "rec_none": "No problems stand out in this data.",
    "ans_scalar_revenue": "Total revenue is {v}.", "ans_scalar_profit": "Total profit is {v}.", "ans_scalar_orders": "There are {v} orders.", "ans_scalar_customers": "There are {v} customers.",
    "ans_scalar_aov": "The average order value is {v}.", "ans_scalar_margin": "The profit margin is {v}.", "ans_scalar_cancel": "The cancellation rate is {v}.",
    "ans_scalar_month_revenue": "Revenue in {month} was {v}.", "ans_scalar_month_profit": "Profit in {month} was {v}.", "ans_scalar_month_orders": "Orders in {month}: {v}.",
    "ans_scalar_month_aov": "Average order value in {month} was {v}.", "ans_scalar_month_margin": "Margin in {month} was {v}.", "ans_scalar_month_cancel": "Cancellation rate in {month} was {v}.",
    "ans_scalar_month_customers": "Customers in {month}: {v}.",
    "ans_rank": "{head} {entity} by {metric}:", "ans_rank_best": "Top {n}", "ans_rank_worst": "Lowest {n}",
    "ent_product": "products", "ent_city": "cities", "ent_customer": "customers", "ent_category": "categories", "ent_payment": "payment methods",
    "met_revenue": "revenue", "met_profit": "profit", "met_orders": "orders",
    "ans_compare": "{metric} in {a} was {va} and in {b} it was {vb}: {dir} {pct:.1f}%.", "dir_up": "up", "dir_down": "down", "dir_flat": "no change",
    "ans_why_drop": "Revenue fell {pct:.1f}% from {prev} ({va}) to {cur} ({vb}). What the data shows:",
    "ans_why_partial": "The latest month is incomplete, so I compared the two months before it.",
    "ans_why_orders": "Orders changed {v:+.1f}% and average order value {a:+.1f}%.", "ans_why_cancel": "Cancellation rate went from {p:.1f}% to {c:.1f}%.",
    "ans_why_driver": "{dim}: {name} lost {amount} of revenue.", "ans_why_limit": "I can only see what is in your file. It does not show outside causes such as promotions, stock-outs or competitors.",
    "ans_no_drop": "Revenue did not fall: {cur} was {vb} against {va} in {prev} ({pct:+.1f}%).",
    "ans_summary": "From {start} to {end}: revenue {rev}, {orders} orders, average order {aov}.", "ans_sum_profit": "Profit {profit} ({margin:.1f}% margin).",
    "ans_sum_top": "Best product: {name} ({share:.0f}% of revenue). Best city: {city}.", "ans_sum_cancel": "Cancellation rate: {rate:.1f}%.",
    "ans_sum_attention": "{n} product(s) need review and {a} notable anomalies were found.",
    "ans_review": "{n} product(s) need review:", "ans_nothing_review": "No product stands out as a problem.", "ans_forecast_head": "Forecast",
    "ans_no_anom": "No unusual events found.", "ans_anomalies": "{n} unusual event(s):",
    "ans_unavailable": "The data cannot answer that yet. It needs a {need} column ({what}).", "ans_not_understood": "I did not understand that question, so I will not guess. Try one of the examples below.",
    "need_cost": "cost or profit", "need_customer": "customer", "need_status": "order status", "need_date": "date", "need_history": "longer history", "need_city": "city", "need_product": "product", "need_category": "category", "need_payment": "payment method",
    "download": "Download", "yes": "Yes", "no": "No", "close": "Close", "version": "Version",
    "health_title": "Business health", "health_sub": "A simple 0-100 score from margin, growth, cancellations, losing products and repeat customers.",
    "h_margin": "Profit margin", "h_growth": "Monthly growth", "h_cancel": "Cancelled orders", "h_losing": "Products losing money", "h_repeat": "Repeat customers",
    "h_good": "Healthy", "h_warn": "Needs attention", "h_risk": "At risk", "h_na": "Not enough data", "health_pts": "points",
    "action_title": "Product action center", "action_sub": "What to fix first, and what to do about it.", "col_problem": "Problem", "col_action": "Suggested action",
    "prob_losing_money": "Selling below cost", "prob_low_margin": "Very thin margin", "prob_declining": "Sales are falling",
    "act_losing": "Raise the price or renegotiate the cost", "act_thin": "Try a small price increase", "act_declining": "Check price, stock and promotion",
    "today_title": "3 things to do today", "today_sub": "The most important actions from your data, most urgent first.",
    "c_margin_pct": "Margin %", "c_change_pct": "Change %", "c_before": "Before", "c_recent": "Recent", "c_avg_unit_cost": "Avg unit cost", "c_cum_share": "Cumulative share %", "c_abc": "Class",
    "c_payment": "Payment", "c_last_order": "Last order", "c_first_order": "First order", "c_days_since": "Days since last order",
    "more_kpis": "More indicators", "preset": "Quick period", "pr_all": "All data", "pr_7": "Last 7 days", "pr_30": "Last 30 days", "pr_90": "Last 90 days", "pr_month": "Last month in data",
    "note_trend": "Best period: {peak}. Weakest: {low}. The best was {ratio:.1f}x the weakest.",
    "note_top": "{name} alone is {pct:.0f}% of your revenue.",
    "note_cust": "Your top {n} customers bring {pct:.0f}% of revenue.",
    "alert_loss": "Losing money: {name}", "alert_loss_sub": "You lose {loss} on it in this period. Raise the price, lower the cost, or stop selling it.",
    "lapsed_title": "Customers who stopped buying", "lapsed_sub": "Good customers with no order for {days}+ days. Contact them first.",
    "lapsed_msg_title": "Ready message (copy and send on WhatsApp)", "lapsed_msg": "Hi! We miss you. Here is a small offer for your next order. Thank you for being our customer.",
}

AR = {
    "app_name": "Rasdix | رصدكس", "tagline": "شوف شغلك بوضوح",
    "nav_home": "الرئيسية", "nav_upload": "رفع البيانات", "nav_preview": "معاينة البيانات", "nav_cleaning": "تنظيف البيانات",
    "nav_overview": "نظرة عامة", "nav_sales": "تحليل المبيعات", "nav_products": "تحليل المنتجات",
      "sim_title": "محاكي الأسعار", "sim_product": "المنتج", "sim_change": "غيّر السعر بنسبة %", "sim_text": "التغير المتوقع في الكمية: {vol}%. التغير في الإيراد: {rev}. التغير في الربح: {prof}.", "sim_note": "تقدير تقريبي: بنفترض إن زيادة السعر 1% بتقلل الكمية حوالي 1%.",
    "due_title": "عملاء جه وقت رجوعهم", "due_sub": "المدة اللي بيشتروا فيها عادةً عدّت. وقت كويس تبعتلهم رسالة واتساب.", "due_none": "مفيش عميل جه وقته دلوقتي.",
    "cash_zero": "المصاريف الثابتة صفر، فالنتيجة أحلى من الواقع. اكتب الإيجار والمرتبات.",
    "c_usual_gap_days": "المدة المعتادة (يوم)", "c_days_since": "أيام من آخر طلب",
    "nav_shop": "أدوات المحل", "shop_title": "أدوات المحل", "shop_intro": "ملخص يومي، هدف الشهر، توقع الكاش وتنبيهات المخزون. بتشتغل بدون إنترنت.",
    "wa_title": "ملخص اليوم للواتساب", "wa_sub": "انسخه وابعته لجروبك. مفيش حاجة بتتبعت لوحدها.",
    "goal_title": "هدف الشهر", "goal_input": "هدف مبيعات الشهر ده", "goal_text": "لحد دلوقتي {got} ({pct}% من الهدف). بالمعدل ده هتخلص قرب {pace}. فاضل {left} يوم ومحتاج {need} في اليوم.",
    "cash_title": "توقع الكاش للشهر الجاي", "cash_fixed": "المصاريف الثابتة الشهرية: إيجار ومرتبات", "cash_text": "المتوقع بعد المصاريف الثابتة: {exp}. المدى المحتمل: من {lo} لحد {hi}.",
    "cash_note": "تقدير بسيط من آخر 30 يوم، مش وعد.", "stock_title": "تنبيهات المخزون", "stock_note": "بطيء = ماتباعش من 30 يوم أو أكتر. سريع = بيتباع أسرع من أغلب المنتجات. إعادة الطلب = تغطية أسبوع للمنتجات السريعة.",
    "days_title": "أحسن أيام الأسبوع", "flag_slow": "بطيء", "flag_fast": "سريع", "flag_normal": "عادي",
    "c_sold_recent": "اتباع (30 يوم)", "c_days_since_sale": "أيام من آخر بيع", "c_flag": "الحالة", "c_reorder_7d": "إعادة طلب (أسبوع)",
    "nav_customers": "عملاؤك (مين المخلص ومين بيسيبك)", "nav_assistant": "اسأل عن متجرك", "nav_reports": "التقارير", "nav_settings": "الإعدادات",
    "nav_insights": "إيه اللي اتغير فجأة وإيه المتوقع",
    "language": "اللغة", "theme_dark": "الوضع الليلي", "currency": "رمز العملة", "currency_help": "يظهر بجانب القيم المالية، مثل ج.م أو $.",
    "hero_sub": "حوّل ملفات المبيعات الخام إلى إجابات وقرارات واضحة. مجاني ومفتوح المصدر وخاص بشكل افتراضي.",
    "start": "ابدأ التحليل", "try_sample": "جرّب البيانات التجريبية", "go_upload": "ارفع ملفي",
    "home_cap1_t": "ارفع وافحص", "home_cap1_d": "Excel أو CSV. نتعرف على الأعمدة والأنواع والقيم الناقصة والتكرار تلقائياً.",
    "home_cap2_t": "نظّف بأمان", "home_cap2_d": "تشوف كل تصحيح مقترح قبل وبعد. ملفك الأصلي مش بيتغير أبداً.",
    "home_cap3_t": "افهم", "home_cap3_d": "مبيعات وأرباح ومنتجات وعملاء وحالات شاذة وتوقعات بنطاق عدم يقين صريح.",
    "home_cap4_t": "اسأل بياناتك", "home_cap4_d": "اسأل بالعربي أو الإنجليزي. الإجابة من أرقامك مع عرض الدليل.",
    "home_cap5_t": "تقرير", "home_cap5_d": "بضغطة واحدة تطلع PDF أو Excel أو CSV تقدر تشاركه.",
    "home_privacy": "ملفك يفضل داخل الجلسة على جهازك. مفيش حاجة بتتبعت لأي خدمة خارجية إلا لو فعّلتها بنفسك.",
    "upload_title": "ارفع بياناتك", "upload_help": "XLSX أو CSV حتى {mb} ميجا. ملف واحد أو أكثر.",
    "upload_drop": "اسحب الملفات هنا أو تصفح", "sheet_pick": "ورقة العمل", "file_loaded": "تم تحميل {name}: {rows} صف و{cols} عمود.",
    "demo_loaded": "تم تحميل البيانات التجريبية.", "demo_store": "متجر إلكتروني تجريبي (6,000 صف)", "demo_messy": "عينة فيها أخطاء (لتجربة التنظيف)",
    "demo_arabic": "عينة Excel بالعربي",
    "err_unsupported_type": "نوع الملف ({ext}) غير مدعوم. استخدم XLSX أو CSV.", "err_empty_file": "الملف فارغ.",
    "err_file_too_big": "حجم الملف أكبر من {mb} ميجا.", "err_bad_excel": "تعذر قراءة ملف Excel. ممكن يكون تالف أو محمي بكلمة مرور.",
    "err_bad_csv": "تعذر قراءة ملف CSV. تأكد إنه ملف نصي عادي.", "err_too_many_rows": "الملف فيه أكتر من {rows} صف.",
    "err_missing_date": "مفيش عمود تاريخ. اختاره من ربط الأعمدة.", "err_missing_revenue": "مفيش عمود إيرادات أو سعر. اختاره من ربط الأعمدة.",
    "merge_files": "دمج الملفات", "merge_note": "الملفات المتطابقة الأعمدة بتتجمع في مجموعة بيانات واحدة.", "files_in_project": "ملفات المشروع",
    "mapping_title": "ربط الأعمدة", "mapping_help": "ربطنا أعمدتك بالحقول القياسية. صحح أي حاجة شكلها غلط.", "not_mapped": "(مش موجود في ملفي)",
    "f_date": "التاريخ", "f_order_id": "رقم الطلب", "f_product": "المنتج", "f_category": "الفئة", "f_quantity": "الكمية", "f_price": "سعر الوحدة",
    "f_revenue": "الإيرادات", "f_cost": "التكلفة", "f_profit": "الربح", "f_customer": "العميل", "f_city": "المدينة", "f_payment": "طريقة الدفع", "f_status": "الحالة",
    "apply_mapping": "تطبيق الربط", "needs_data": "ارفع ملف أو حمّل البيانات التجريبية الأول.", "go_to_upload": "اذهب لرفع البيانات",
    "preview_title": "معاينة البيانات", "rows": "الصفوف", "columns": "الأعمدة", "date_range": "الفترة", "health": "درجة جودة البيانات",
    "health_completeness": "الاكتمال", "health_uniqueness": "بدون تكرار", "health_validity": "قيم صحيحة", "health_consistency": "أسماء متسقة", "health_richness": "أعمدة مفيدة",
    "col_types": "الأعمدة المكتشفة", "what_we_can": "إيه اللي تقدر تجاوب عليه بياناتك", "cap_yes": "متاح", "cap_no": "ناقص",
    "cap_revenue": "المبيعات", "cap_profit": "الأرباح (تحتاج تكلفة)", "cap_products": "المنتجات", "cap_customers": "العملاء", "cap_cities": "المدن", "cap_payments": "طرق الدفع",
    "cap_categories": "الفئات", "cap_status": "حالة الطلب", "cap_dates": "التواريخ", "cap_orders": "أرقام الطلبات",
    "clean_title": "تنظيف البيانات", "clean_intro": "مفيش حاجة بتتغير إلا لما تطبقها. البيانات الأصلية سليمة وتقدر ترجع ليها في أي وقت.",
    "no_issues": "ملقيناش مشاكل. البيانات نضيفة.",
    "issue_missing_values": "قيم ناقصة", "issue_duplicate_rows": "صفوف مكررة", "issue_bad_dates": "تواريخ مش مقروءة", "issue_future_dates": "تواريخ في المستقبل",
    "issue_old_dates": "تواريخ قبل سنة 2000", "issue_negative_values": "قيم سالبة", "issue_zero_values": "قيم صفرية", "issue_cost_above_price": "تكلفة أعلى بكتير من سعر البيع",
    "issue_extreme_values": "قيم متطرفة", "issue_inconsistent_names": "أسماء مكتوبة بأكتر من شكل",
    "issue_count": "{count} حالة", "issue_review": "تحتاج مراجعتك", "issue_fixable": "ممكن تصحيحها",
    "fix_title": "اختر التصحيحات", "fix_dups": "احذف الصفوف المكررة", "fix_dates": "احذف الصفوف اللي تاريخها مش مقروء", "fix_norev": "احذف الصفوف بدون إيرادات",
    "fix_names": "وحّد الأسماء اللي بتختلف في الحروف أو المسافات فقط", "fix_trim": "امسح المسافات الزايدة", "fix_neg": "الأرقام السالبة", "fix_neg_none": "سيبها زي ما هي",
    "fix_neg_abs": "حوّلها لأرقام موجبة", "fix_neg_drop": "احذف الصفوف دي", "fix_fill": "املأ النصوص الناقصة بـ", "fix_fill_none": "سيبها فاضية",
    "preview_fix": "معاينة التغييرات", "apply_fix": "طبّق على تحليلي", "undo_fix": "ارجع للبيانات الأصلية", "before": "قبل", "after": "بعد",
    "rows_before_after": "الصفوف: {a} قبل، {b} بعد.", "fix_applied": "تم تطبيق التنظيف. ملفك الأصلي لم يتغير.", "fix_reset": "رجعنا للبيانات الأصلية.",
    "log": "إيه اللي اتغير", "download_clean": "تحميل CSV بعد التنظيف",
    "overview_title": "نظرة عامة", "filters": "الفلاتر", "period": "الفترة", "all_products": "المنتجات", "all_cities": "المدن", "all_payments": "طرق الدفع",
    "all_categories": "الفئات", "show_cancelled": "أدخل الطلبات الملغية في الرسوم", "compare_prev": "قارن بالفترة السابقة", "kpi_choose": "المؤشرات المعروضة",
    "reset_filters": "إعادة ضبط الفلاتر", "no_data_filters": "مفيش صفوف تطابق الفلاتر دي.",
    "k_revenue": "إجمالي الإيرادات", "k_profit": "إجمالي الأرباح", "k_orders": "عدد الطلبات", "k_aov": "متوسط قيمة الطلب", "k_margin": "هامش الربح",
    "k_customers": "عدد العملاء", "k_cancel": "معدل الإلغاء", "k_growth": "معدل النمو", "k_units": "الوحدات المباعة",
    "growth_note": "النمو بيقارن الفترة المختارة بفترة مساوية ليها قبلها.", "growth_na": "التاريخ غير كافٍ", "growth_month_note": "آخر شهر مقابل اللي قبله",
    "profit_na": "أضف عمود تكلفة أو ربح لتشوف الأرباح.", "vs_prev": "مقارنة بالفترة السابقة",
    "chart_revenue_trend": "الإيرادات عبر الزمن", "chart_profit_trend": "الأرباح عبر الزمن", "chart_top_products": "أفضل المنتجات حسب الإيرادات", "chart_by_city": "الإيرادات حسب المدينة",
    "chart_by_payment": "الإيرادات حسب طريقة الدفع", "chart_by_category": "الإيرادات حسب الفئة", "chart_weekday": "الإيرادات حسب اليوم", "weekdays": "الاثنين,الثلاثاء,الأربعاء,الخميس,الجمعة,السبت,الأحد",
    "chart_orders_trend": "الطلبات عبر الزمن", "chart_aov_trend": "متوسط قيمة الطلب عبر الزمن", "prev_period": "الفترة السابقة",
    "sales_title": "تحليل المبيعات", "compare_two": "قارن بين فترتين", "period_a": "الفترة أ", "period_b": "الفترة ب", "change": "التغيير",
    "cancel_by_payment": "معدل الإلغاء حسب طريقة الدفع", "cancel_by_city": "معدل الإلغاء حسب المدينة", "city_month_heat": "الإيرادات حسب المدينة والشهر",
    "auto_chart": "منشئ الرسوم التلقائي", "auto_chart_help": "اختر أي عمودين وإحنا نختار نوع الرسم.", "x_axis": "عمود التجميع أو التاريخ", "y_axis": "عمود القيمة",
    "products_title": "تحليل المنتجات", "top_by_revenue": "الأعلى إيراداً", "top_by_profit": "الأعلى ربحاً", "weakest": "الأضعف أداءً", "low_margin": "منتجات بهامش ربح ضعيف",
    "losing_money": "منتجات بتخسر", "declining": "منتجات مبيعاتها بتنزل", "decl_note": "آخر ثلث من الفترة مقارنة بالثلث اللي قبله.",
    "price_vs_cost": "سعر البيع مقابل التكلفة", "abc": "المنتجات اللي شايلة الشغل (ABC)", "abc_note": "A = المنتجات اللي بتجيب أول 80% من الإيرادات. B = الـ15% اللي بعدها. C = الباقي.",
    "compare_products": "قارن بين منتجات", "compare_pick": "اختر اتنين", "cat_title": "تحليل الفئات", "none_found": "مفيش نتائج.",
    "c_product": "المنتج", "c_category": "الفئة", "c_revenue": "الإيرادات", "c_profit": "الربح", "c_orders": "الطلبات", "c_quantity": "الوحدات", "c_margin": "الهامش %", "c_avg_price": "متوسط السعر",
    "c_avg_cost": "متوسط التكلفة", "c_change": "التغيير %", "c_city": "المدينة", "c_customers": "العملاء", "c_customer": "العميل", "c_avg_order": "متوسط الطلب", "c_first": "أول طلب", "c_last": "آخر طلب",
    "c_recency": "أيام منذ آخر طلب", "c_frequency": "الطلبات", "c_monetary": "الإنفاق", "c_segment": "الشريحة", "c_reason": "السبب", "c_value": "القيمة", "c_name": "الاسم", "c_impact": "التغير في الإيرادات",
    "c_period": "الفترة", "c_forecast": "التوقع", "c_lower": "الأدنى", "c_upper": "الأعلى", "c_when": "التاريخ", "c_kind": "النوع", "c_expected": "المتوقع", "c_severity": "الأهمية", "c_subject": "الموضوع", "c_month": "الشهر",
    "reason_losing_money": "بيع بأقل من التكلفة", "reason_low_margin": "هامش ضعيف", "reason_declining": "مبيعات منخفضة",
    "customers_title": "تحليل العملاء", "cust_total": "العملاء", "cust_repeat": "العملاء المتكررون", "cust_repeat_rate": "معدل التكرار", "cust_avg": "متوسط الإنفاق", "cust_top10": "حصة أفضل 10 من الإيرادات",
    "cust_top": "أفضل العملاء", "cust_new_ret": "عملاء جدد مقابل عائدين", "new": "جدد", "returning": "عائدون", "cust_segments": "العملاء حسب القيمة",
    "seg_high": "قيمة عالية", "seg_medium": "قيمة متوسطة", "seg_low": "قيمة منخفضة", "rfm_title": "شرائح RFM", "rfm_help": "R = من أمتى، F = كام مرة، M = كام فلوس. من 1 إلى 5.",
    "rfm_champions": "أبطال", "rfm_loyal": "أوفياء", "rfm_new": "جدد", "rfm_at_risk": "معرضون للفقد", "rfm_lost": "مفقودون", "rfm_potential": "واعدون",
    "geo_title": "المدن والمناطق", "no_customer_col": "أضف عمود عميل لتفتح تحليل العملاء.", "no_city_col": "أضف عمود مدينة لتفتح تحليل المدن.",
    "insights_title": "الشذوذ والتوقعات", "anomalies": "الحالات غير الطبيعية", "why_flagged": "ليه اتعلّمت", "impact": "الأثر على الإيرادات", "no_anomalies": "ملقيناش حاجة غير عادية.",
    "sev_high": "عالية", "sev_medium": "متوسطة", "sev_low": "منخفضة",
    "an_sales_spike": "ارتفاع مفاجئ في الإيرادات", "an_sales_drop": "انخفاض في الإيرادات", "an_cancel_spike": "ارتفاع في الإلغاء", "an_big_order": "طلب كبير بشكل غير عادي",
    "an_price_shift": "تغير كبير في السعر", "an_segment_drop": "انخفاض حاد في شريحة",
    "an_why_sales_spike": "الإيرادات كانت {value} مقابل حوالي {expected} متوقعة للفترة دي.", "an_why_sales_drop": "الإيرادات كانت {value} مقابل حوالي {expected} متوقعة للفترة دي.",
    "an_why_cancel_spike": "معدل الإلغاء كان {value:.1f}% مقابل {expected:.1f}% في العادة.", "an_why_big_order": "الطلب {subject} إجماليه {value}، والطلب المعتاد حوالي {expected}.",
    "an_why_price_shift": "{subject}: متوسط السعر اتحرك من {expected} إلى {value} ({score:+.0f}%).", "an_why_segment_drop": "{subject}: {value} الشهر الأخير مقابل متوسط حديث {expected}.",
    "forecast_title": "توقع المبيعات", "fc_actual": "الفعلي", "fc_forecast": "التوقع", "fc_range": "نطاق عدم اليقين", "fc_horizon": "عدد الفترات المتوقعة", "fc_freq_D": "يوم", "fc_freq_W": "أسبوع", "fc_freq_MS": "شهر",
    "fc_method": "الطريقة: اتجاه عام مع نمط أسبوعي أو موسمي. بسيطة عن قصد عشان تفهم إزاي بتشتغل.", "fc_accuracy": "خطأ الاختبار الرجعي (MAPE): {mape:.0f}%. كل ما قل كان أحسن.",
    "fc_trend": "الاتجاه: {pct:+.1f}% من متوسط المستوى لكل فترة.", "fc_not_enough": "التاريخ غير كافٍ للتوقع. محتاجين على الأقل {n} فترة.",
    "fc_low_accuracy": "النمط في البيانات دي مشوّش. اعتبر التوقع دليل تقريبي واقرأ النطاق مش الخط.",
    "fc_short": "التاريخ قصير. النطاق واسع لسبب.", "fc_total": "الإجمالي المتوقع لـ{n} {unit} القادمة: {mid} (غالباً بين {lo} و{hi}).",
    "assistant_title": "مساعد الأعمال الذكي", "assistant_intro": "اسأل عن بياناتك بالعربي أو الإنجليزي. الإجابات محسوبة من ملفك. لو البيانات مش بتجاوب بقولك.",
    "ask_placeholder": "اسأل عن بياناتك، مثلاً: ما أفضل 5 منتجات من حيث الربح؟", "examples": "جرّب تسأل", "ask": "اسأل", "evidence": "مصدر الإجابة",
    "ex1": "ما إجمالي أرباحي؟", "ex2": "ما أفضل 5 منتجات من حيث الربح؟", "ex3": "قارن مبيعات يناير وفبراير", "ex4": "لماذا انخفضت المبيعات؟",
    "ex5": "ما المنتجات التي تحتاج إلى مراجعة؟", "ex6": "اعمل لي ملخصاً لأداء المتجر", "ex7": "ما المدينة الأعلى مبيعاً؟", "ex8": "توقع مبيعاتي القادمة",
    "llm_title": "اختياري: اربط نموذج ذكاء اصطناعي خاص بيك", "llm_off": "مغلق. كل حاجة بتشتغل على جهازك.",
    "llm_help": "لو فعّلته، بيتبعت أرقام ملخصة بس (إجماليات وجداول أعلى 10)، مش صفوف خام ولا أسماء عملاء. إنت اللي بتختار المزود.",
    "llm_enable": "فاهم وموافق على إرسال أرقام ملخصة لهذا المزود", "llm_url": "رابط API الأساسي (متوافق مع OpenAI)", "llm_model": "اسم النموذج", "llm_key": "مفتاح API (بيتحفظ في الذاكرة بس)",
    "llm_polish": "أعد صياغة إجاباتي بلغة أوضح", "llm_error": "تعذر الوصول للنموذج: {err}. هعرض الإجابة المحلية.",
    "reports_title": "التقارير", "report_intro": "أنشئ تقريراً من الفلاتر الحالية.", "report_lang": "لغة التقرير", "report_name": "اسم النشاط",
    "report_pii": "أخفِ أسماء العملاء في التقرير (C-1, C-2...)", "gen_pdf": "إنشاء تقرير PDF", "gen_xlsx": "إنشاء تقرير Excel", "gen_csv": "إنشاء CSV (البيانات بعد التنظيف)",
    "dl_pdf": "تحميل PDF", "dl_xlsx": "تحميل Excel", "dl_csv": "تحميل CSV", "creating": "جاري إنشاء الملف...", "report_ready": "ملفك جاهز.",
    "rep_title": "تقرير أداء الأعمال", "rep_exec": "الملخص التنفيذي", "rep_kpis": "مؤشرات الأداء الرئيسية", "rep_sales": "تحليل المبيعات", "rep_profit": "تحليل الأرباح",
    "rep_products": "أفضل المنتجات", "rep_customers": "تحليل العملاء", "rep_anomalies": "الأحداث غير العادية", "rep_recs": "التوصيات", "rep_forecast": "التوقعات", "rep_generated": "تم إنشاؤه بواسطة Rasdix | رصدكس",
    "rep_period": "الفترة", "rep_note": "كل الأرقام محسوبة من الملف المرفوع. الرسوم والتوصيات تلقائية وتحتاج مراجعة قبل اتخاذ القرارات.",
    "rep_exec_text": "بين {start} و{end} بلغت الإيرادات {rev} من {orders} طلب (متوسط الطلب {aov}).{profit} أفضل منتج من حيث الإيرادات كان {top}.{cancel}",
    "rep_exec_profit": " بلغ الربح {profit} (هامش {margin:.1f}%).", "rep_exec_cancel": " تم إلغاء {rate:.1f}% من الطلبات.",
    "settings_title": "الإعدادات", "privacy_title": "الخصوصية والحدود", "privacy_text": "Rasdix | رصدكس بيشتغل على جهازك. الملفات بتتقرا كبيانات فقط: مفيش ماكرو أو معادلات بتتنفذ. البيانات المرفوعة بتفضل في الذاكرة طول الجلسة ولا تُحفظ إلا لو نزّلت حاجة. مفيش بيانات بتتبعت لأي مكان إلا لو فعّلت نموذج الذكاء الاصطناعي الاختياري ووافقت. أسماء العملاء ممكن تتخفى في التقارير. الحدود: ملفات حتى {mb} ميجا و{rows} صف. التوقعات والتوصيات تقديرات إحصائية مش ضمانات.",
    "clear_data": "امسح كل البيانات من الجلسة", "cleared": "تم مسح بيانات الجلسة.", "about": "Rasdix | رصدكس مجاني ومفتوح المصدر (MIT).",
    "rec_losing": "{n} منتج بيتباع بأقل من التكلفة. أكبر خسارة في {name} ({loss}). ارفع سعره أو فاوض على التكلفة أو وقف بيعه.",
    "rec_thin": "{n} منتج هامشه أقل من 10%. {name} عند {margin:.1f}%. زيادة بسيطة في السعر هتفرق.",
    "rec_focus": "{a} من {total} منتج بيجيبوا 80% من الإيرادات. ركّز على توفير {top} وباقي الأكثر مبيعاً الأول.",
    "rec_declining": "{n} منتج مبيعاته أقل من قبل. {name} نزل {drop:.0f}%. راجع السعر والمخزون والعروض.",
    "rec_cancel": "{rate:.1f}% من الطلبات بتتلغي. ده عالي. شوف الأسباب وأي طرق دفع أو مدن بتلغي أكتر.",
    "rec_cancel_dim": "{name} معدل الإلغاء فيه {rate:.1f}% مقابل {avg:.1f}% إجمالاً. ادخل على السبب.",
    "rec_concentration": "أفضل 10 عملاء بيجيبوا {share:.0f}% من الإيرادات. خسارة واحد منهم هتأثر. خليك قريب منهم.",
    "rec_repeat_low": "{rate:.0f}% بس من العملاء اشتروا أكتر من مرة. سبب للرجوع (عروض، تذكير) هيفيد.",
    "rec_at_risk": "{n} عميل كويس مشتروش من فترة، قيمتهم لحد دلوقتي {value}. تواصل معاهم.",
    "rec_city_drop": "الإيرادات في {name} نزلت {drop:.0f}% عن متوسطها الأخير. شوف إيه اللي اتغير هناك.",
    "rec_trend": "اتجاه الإيرادات {pct:+.1f}% من المتوسط لكل فترة.", "rec_none": "مفيش مشاكل واضحة في البيانات دي.",
    "ans_scalar_revenue": "إجمالي الإيرادات {v}.", "ans_scalar_profit": "إجمالي الأرباح {v}.", "ans_scalar_orders": "عدد الطلبات {v}.", "ans_scalar_customers": "عدد العملاء {v}.",
    "ans_scalar_aov": "متوسط قيمة الطلب {v}.", "ans_scalar_margin": "هامش الربح {v}.", "ans_scalar_cancel": "معدل الإلغاء {v}.",
    "ans_scalar_month_revenue": "إيرادات {month} كانت {v}.", "ans_scalar_month_profit": "أرباح {month} كانت {v}.", "ans_scalar_month_orders": "طلبات {month}: {v}.",
    "ans_scalar_month_aov": "متوسط قيمة الطلب في {month} كان {v}.", "ans_scalar_month_margin": "الهامش في {month} كان {v}.", "ans_scalar_month_cancel": "معدل الإلغاء في {month} كان {v}.",
    "ans_scalar_month_customers": "عملاء {month}: {v}.",
    "ans_rank": "{head} {entity} حسب {metric}:", "ans_rank_best": "أعلى {n}", "ans_rank_worst": "أقل {n}",
    "ent_product": "المنتجات", "ent_city": "المدن", "ent_customer": "العملاء", "ent_category": "الفئات", "ent_payment": "طرق الدفع",
    "met_revenue": "الإيرادات", "met_profit": "الربح", "met_orders": "الطلبات",
    "ans_compare": "{metric} في {a} كان {va} وفي {b} كان {vb}: {dir} {pct:.1f}%.", "dir_up": "زيادة", "dir_down": "انخفاض", "dir_flat": "بدون تغيير",
    "ans_why_drop": "الإيرادات نزلت {pct:.1f}% من {prev} ({va}) إلى {cur} ({vb}). اللي بتقوله البيانات:",
    "ans_why_partial": "الشهر الأخير مش مكتمل، فقارنت الشهرين اللي قبله.",
    "ans_why_orders": "الطلبات اتغيرت {v:+.1f}% ومتوسط قيمة الطلب {a:+.1f}%.", "ans_why_cancel": "معدل الإلغاء راح من {p:.1f}% إلى {c:.1f}%.",
    "ans_why_driver": "{dim}: {name} خسر {amount} من الإيرادات.", "ans_why_limit": "أنا شايف اللي في ملفك بس. مش بيبين أسباب خارجية زي العروض أو نفاد المخزون أو المنافسين.",
    "ans_no_drop": "الإيرادات ما نزلتش: {cur} كانت {vb} مقابل {va} في {prev} ({pct:+.1f}%).",
    "ans_summary": "من {start} إلى {end}: الإيرادات {rev}، {orders} طلب، متوسط الطلب {aov}.", "ans_sum_profit": "الربح {profit} (هامش {margin:.1f}%).",
    "ans_sum_top": "أفضل منتج: {name} ({share:.0f}% من الإيرادات). أفضل مدينة: {city}.", "ans_sum_cancel": "معدل الإلغاء: {rate:.1f}%.",
    "ans_sum_attention": "{n} منتج يحتاج مراجعة، و{a} حالة غير عادية مهمة.",
    "ans_review": "{n} منتج يحتاج مراجعة:", "ans_nothing_review": "مفيش منتج واضح إنه مشكلة.", "ans_forecast_head": "التوقع",
    "ans_no_anom": "ملقيناش أحداث غير عادية.", "ans_anomalies": "{n} حدث غير عادي:",
    "ans_unavailable": "البيانات مش بتجاوب على ده لسه. محتاجة عمود {need} ({what}).", "ans_not_understood": "مفهمتش السؤال ده، ومش هخمّن. جرّب واحد من الأمثلة تحت.",
    "need_cost": "تكلفة أو ربح", "need_customer": "عميل", "need_status": "حالة الطلب", "need_date": "تاريخ", "need_history": "تاريخ أطول", "need_city": "مدينة", "need_product": "منتج", "need_category": "فئة", "need_payment": "طريقة دفع",
    "download": "تحميل", "yes": "نعم", "no": "لا", "close": "إغلاق", "version": "الإصدار",
    "health_title": "صحة النشاط", "health_sub": "درجة بسيطة من 100 مبنية على الهامش والنمو والإلغاء والمنتجات الخاسرة وتكرار الشراء.",
    "h_margin": "هامش الربح", "h_growth": "النمو الشهري", "h_cancel": "الطلبات الملغية", "h_losing": "منتجات بتخسر", "h_repeat": "عملاء بيرجعوا يشتروا",
    "h_good": "كويس", "h_warn": "محتاج انتباه", "h_risk": "في خطر", "h_na": "البيانات مش كفاية", "health_pts": "نقطة",
    "action_title": "مركز قرارات المنتجات", "action_sub": "إيه اللي تصلحه الأول وتعمل فيه إيه.", "col_problem": "المشكلة", "col_action": "اللي المفروض تعمله",
    "prob_losing_money": "بيتباع بأقل من التكلفة", "prob_low_margin": "هامش ربح ضعيف جدًا", "prob_declining": "مبيعاته بتنزل",
    "act_losing": "ارفع السعر أو فاوض على التكلفة", "act_thin": "جرّب ترفع السعر شوية", "act_declining": "راجع السعر والمخزون والعروض",
    "today_title": "٣ حاجات تعملها النهاردة", "today_sub": "أهم القرارات من بياناتك، الأهم الأول.",
    "c_margin_pct": "الهامش %", "c_change_pct": "التغيّر %", "c_before": "قبل", "c_recent": "مؤخرًا", "c_avg_unit_cost": "متوسط تكلفة الوحدة", "c_cum_share": "النسبة التراكمية %", "c_abc": "الفئة",
    "c_payment": "الدفع", "c_last_order": "آخر طلب", "c_first_order": "أول طلب", "c_days_since": "أيام من آخر طلب",
    "more_kpis": "مؤشرات أكتر", "preset": "فترة سريعة", "pr_all": "كل البيانات", "pr_7": "آخر 7 أيام", "pr_30": "آخر 30 يوم", "pr_90": "آخر 90 يوم", "pr_month": "آخر شهر في البيانات",
    "note_trend": "أحسن فترة: {peak}. أضعف فترة: {low}. الأحسن كانت {ratio:.1f} ضعف الأضعف.",
    "note_top": "{name} لوحده بيمثل {pct:.0f}% من إيراداتك.",
    "note_cust": "أفضل {n} عميل بيجيبوا {pct:.0f}% من الإيراد.",
    "alert_loss": "بيخسّرك: {name}", "alert_loss_sub": "بتخسر {loss} عليه في الفترة دي. ارفع السعر أو قلل التكلفة أو وقف بيعه.",
    "lapsed_title": "عملاء بطلوا يشتروا", "lapsed_sub": "عملاء كويسين من غير طلب بقالهم {days}+ يوم. كلمهم الأول.",
    "lapsed_msg_title": "رسالة جاهزة (انسخها وابعتها واتساب)", "lapsed_msg": "أهلًا! وحشتنا. جهزنالك عرض بسيط على طلبك الجاي. شكرًا إنك عميلنا.",
}

STRINGS = {"en": EN, "ar": AR}


def tr(lang: str, key: str, **kw) -> str:
    s = STRINGS.get(lang, EN).get(key) or EN.get(key) or key
    try:
        return s.format(**kw) if kw else s
    except (KeyError, IndexError, ValueError):
        return s


# ------------------------------------------------------------------ number formatting
_AR_DIGITS = str.maketrans("0123456789", "٠١٢٣٤٥٦٧٨٩")


def fmt_num(v, decimals: int = 0, lang: str = "en") -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "-"
    return f"{v:,.{decimals}f}"


def fmt_money(v, currency: str = "", lang: str = "en") -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "-"
    a = abs(v)
    if a >= 1_000_000:
        s = f"{v / 1_000_000:,.2f}M"
    elif a >= 100_000:
        s = f"{v / 1_000:,.0f}K"
    else:
        s = f"{v:,.0f}"
    return f"{s} {currency}".strip()


def fmt_pct(v, decimals: int = 1) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return "-"
    return f"{v:.{decimals}f}%"


def fmt_delta(v) -> str:
    if v is None or (isinstance(v, float) and math.isnan(v)):
        return ""
    return f"{'▲' if v > 0 else ('▼' if v < 0 else '■')} {abs(v):.1f}%"


# ------------------------------------------------------------------ renderers
def render_recommendation(lang: str, rec: dict, currency: str = "") -> str:
    p = dict(rec["params"])
    for k in ("loss", "value"):
        if k in p:
            p[k] = fmt_money(p[k], currency)
    if lang == "ar":  # isolate Latin names so Arabic sentences keep their order
        for k in ("name", "top", "dim"):
            if k in p and isinstance(p[k], str):
                p[k] = "\u2068" + p[k] + "\u2069"
    return tr(lang, rec["key"], **p)


def render_anomaly(lang: str, a, currency: str = "") -> tuple[str, str]:
    title = tr(lang, f"an_{a.kind}")
    if a.kind in ("cancel_spike",):
        why = tr(lang, "an_why_cancel_spike", value=a.value, expected=a.expected)
    elif a.kind == "price_shift":
        why = tr(lang, "an_why_price_shift", subject=a.subject, value=fmt_num(a.value, 0), expected=fmt_num(a.expected, 0), score=a.score)
    elif a.kind == "big_order":
        why = tr(lang, "an_why_big_order", subject=a.subject, value=fmt_money(a.value, currency), expected=fmt_money(a.expected, currency))
    elif a.kind == "segment_drop":
        why = tr(lang, "an_why_segment_drop", subject=a.subject, value=fmt_money(a.value, currency), expected=fmt_money(a.expected, currency))
    else:
        why = tr(lang, f"an_why_{a.kind}", value=fmt_money(a.value, currency), expected=fmt_money(a.expected, currency))
    return title, why


def render_answer(lang: str, ans, currency: str = "") -> str:
    k, p = ans.key, ans.params
    M = lambda v: fmt_money(v, currency)
    if k == "scalar" or k == "scalar_month":
        m = p["metric"]
        v = p["value"]
        s = {"revenue": M(v), "profit": M(v), "aov": M(v), "orders": fmt_num(v), "customers": fmt_num(v), "margin": fmt_pct(v), "cancel": fmt_pct(v)}[m]
        if k == "scalar":
            return tr(lang, f"ans_scalar_{m}", v=s)
        return tr(lang, f"ans_scalar_month_{m}", v=s, month=p["month"])
    if k == "rank":
        head = tr(lang, "ans_rank_worst" if p["worst"] else "ans_rank_best", n=p["n"])
        return tr(lang, "ans_rank", head=head, entity=tr(lang, f"ent_{p['entity']}"), metric=tr(lang, f"met_{p['metric']}"))
    if k == "compare_months":
        m = p["metric"]
        fmt = (lambda v: fmt_pct(v)) if m in ("margin", "cancel") else ((lambda v: fmt_num(v)) if m in ("orders", "customers") else M)
        ch = p["change"]
        d = "dir_flat" if (ch != ch or abs(ch) < 0.05) else ("dir_up" if ch > 0 else "dir_down")
        return tr(lang, "ans_compare", metric=tr(lang, f"met_{m}") if f"met_{m}" in EN else tr(lang, f"k_{m}"), a=p["a"], b=p["b"], va=fmt(p["va"]), vb=fmt(p["vb"]),
                  dir=tr(lang, d), pct=abs(ch) if ch == ch else 0.0)
    if k == "why_drop":
        lines = [tr(lang, "ans_why_drop", pct=abs(p["change"]), prev=p["prev"], cur=p["cur"], va=M(p["va"]), vb=M(p["vb"]))]
        if p.get("partial_note"):
            lines.append(tr(lang, "ans_why_partial"))
        if "orders_change" in p:
            lines.append(tr(lang, "ans_why_orders", v=p["orders_change"], a=p["aov_change"]))
        if "cancel_cur" in p and abs(p["cancel_cur"] - p["cancel_prev"]) >= 0.5:
            lines.append(tr(lang, "ans_why_cancel", p=p["cancel_prev"], c=p["cancel_cur"]))
        if ans.table is not None:
            for _, r in ans.table.iterrows():
                lines.append(tr(lang, "ans_why_driver", dim=tr(lang, f"ent_{r['dimension']}"), name=r["name"], amount=M(abs(r["change"]))))
        lines.append(tr(lang, "ans_why_limit"))
        return "\n\n".join(lines)
    if k == "no_drop":
        return tr(lang, "ans_no_drop", cur=p["cur"], prev=p["prev"], va=M(p["va"]), vb=M(p["vb"]), pct=p["change"] if p["change"] == p["change"] else 0.0)
    if k == "summary":
        lines = [tr(lang, "ans_summary", start=p.get("start", "?"), end=p.get("end", "?"), rev=M(p["revenue"]), orders=fmt_num(p["orders"]), aov=M(p["aov"]))]
        if p.get("profit") == p.get("profit") and p.get("profit") is not None:
            lines.append(tr(lang, "ans_sum_profit", profit=M(p["profit"]), margin=p["margin"]))
        if "top_product" in p:
            lines.append(tr(lang, "ans_sum_top", name=p["top_product"], share=p["top_product_share"], city=p.get("top_city", "-")))
        if p.get("cancel_rate") == p.get("cancel_rate"):
            lines.append(tr(lang, "ans_sum_cancel", rate=p["cancel_rate"]))
        lines.append(tr(lang, "ans_sum_attention", n=p["review_count"], a=p["anomaly_count"]))
        return "\n\n".join(lines)
    if k == "review":
        return tr(lang, "ans_review", n=p["n"])
    if k == "nothing_to_review":
        return tr(lang, "ans_nothing_review")
    if k == "forecast":
        unit = tr(lang, f"fc_freq_{p['freq']}")
        s = tr(lang, "fc_total", n=p["periods"], unit=unit, mid=M(p["total"]), lo=M(p["lower"]), hi=M(p["upper"]))
        if p.get("mape") is not None:
            s += "\n\n" + tr(lang, "fc_accuracy", mape=p["mape"])
        if p.get("warning") == "low_accuracy":
            s += "\n\n" + tr(lang, "fc_low_accuracy")
        return s
    if k == "no_anomalies":
        return tr(lang, "ans_no_anom")
    if k == "anomalies":
        return tr(lang, "ans_anomalies", n=p["n"])
    if k == "unavailable":
        need = tr(lang, f"need_{p['need']}") if f"need_{p['need']}" in EN else p["need"]
        what = tr(lang, f"met_{p['what']}") if f"met_{p['what']}" in EN else (tr(lang, f"ent_{p['what']}") if f"ent_{p['what']}" in EN else p["what"])
        return tr(lang, "ans_unavailable", need=need, what=what)
    return tr(lang, "ans_not_understood")
