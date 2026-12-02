from pathlib import Path
import pandas as pd

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import cm

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak
)

# Project paths
root = Path(__file__).resolve().parent.parent
results_dir = root / "results" / "csv"
visuals_dir = root / "visuals"
documentation_dir = root / "documentation"

documentation_dir.mkdir(exist_ok=True)

output_file = documentation_dir / "Olist_Business_Analysis_Report.pdf"

# Colours
BLUE = colors.HexColor("#2563EB")
NAVY = colors.HexColor("#0F172A")
GREY = colors.HexColor("#64748B")
LIGHT_BLUE = colors.HexColor("#EFF6FF")
LIGHT_GREY = colors.HexColor("#F1F5F9")
WHITE = colors.white

# Document setup
doc = SimpleDocTemplate(
    str(output_file),
    pagesize=A4,
    rightMargin=1.8 * cm,
    leftMargin=1.8 * cm,
    topMargin=2 * cm,
    bottomMargin=2 * cm,
    title="Olist E-Commerce Business Analysis",
    author="Jomana Sherif"
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="CoverTitle",
    fontName="Helvetica-Bold",
    fontSize=32,
    leading=39,
    textColor=NAVY,
    alignment=TA_CENTER,
    spaceAfter=20
))

styles.add(ParagraphStyle(
    name="CoverSubtitle",
    fontName="Helvetica",
    fontSize=16,
    leading=23,
    textColor=GREY,
    alignment=TA_CENTER
))

styles.add(ParagraphStyle(
    name="SectionTitle",
    fontName="Helvetica-Bold",
    fontSize=22,
    leading=28,
    textColor=BLUE,
    spaceAfter=16
))

styles.add(ParagraphStyle(
    name="SubsectionTitle",
    fontName="Helvetica-Bold",
    fontSize=14,
    leading=19,
    textColor=NAVY,
    spaceBefore=12,
    spaceAfter=8
))

styles.add(ParagraphStyle(
    name="ReportBody",
    fontName="Helvetica",
    fontSize=10.5,
    leading=15,
    textColor=NAVY,
    spaceAfter=8
))

styles.add(ParagraphStyle(
    name="FigureCaption",
    fontName="Helvetica",
    fontSize=9,
    leading=13,
    textColor=GREY,
    alignment=TA_CENTER,
    spaceAfter=12
))

story = []

# Report functions
def heading(text):
    story.append(Paragraph(text, styles["SectionTitle"]))


def subheading(text):
    story.append(Paragraph(text, styles["SubsectionTitle"]))


def body(text):
    story.append(Paragraph(text, styles["ReportBody"]))


def space(height=0.4):
    story.append(Spacer(1, height * cm))


def new_page():
    story.append(PageBreak())


def chart(filename, caption):
    image = Image(str(visuals_dir / filename))

    scale = min(
        17 * cm / image.imageWidth,
        13 * cm / image.imageHeight
    )

    image.drawWidth = image.imageWidth * scale
    image.drawHeight = image.imageHeight * scale
    image.hAlign = "CENTER"

    story.append(image)
    story.append(
        Paragraph(caption, styles["FigureCaption"])
    )


def page_footer(canvas, doc):
    canvas.saveState()

    width, height = A4

    if doc.page > 1:
        canvas.setStrokeColor(LIGHT_GREY)
        canvas.line(
            1.8 * cm,
            height - 1.3 * cm,
            width - 1.8 * cm,
            height - 1.3 * cm
        )

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(GREY)

        canvas.drawString(
            1.8 * cm,
            height - 1.1 * cm,
            "OLIST | E-COMMERCE BUSINESS ANALYSIS"
        )

        canvas.drawString(
            1.8 * cm,
            1 * cm,
            "UneeQ Interns | Data Analysis"
        )

        canvas.drawRightString(
            width - 1.8 * cm,
            1 * cm,
            str(doc.page)
        )

    canvas.restoreState()


# Cover page
space(3)

story.append(Paragraph(
    "OLIST E-COMMERCE",
    styles["CoverTitle"]
))

story.append(Paragraph(
    "Business Analysis Report",
    styles["CoverTitle"]
))

story.append(Paragraph(
    "Sales, Customer Behaviour and Operational Performance",
    styles["CoverSubtitle"]
))

space(1.5)

story.append(Paragraph(
    "Historical Marketplace Analysis | 2016-2018",
    styles["CoverSubtitle"]
))

space(3)

story.append(Paragraph(
    "<b>Prepared by Jomana Sherif</b>",
    styles["CoverSubtitle"]
))

space(0.5)

story.append(Paragraph(
    "UneeQ Interns - Data Analysis Internship",
    styles["CoverSubtitle"]
))

story.append(Paragraph(
    "Batch 36 | Task 1",
    styles["CoverSubtitle"]
))

space(0.5)

story.append(Paragraph(
    "December 2026",
    styles["CoverSubtitle"]
))

space(2)

story.append(Paragraph(
    "MySQL | Python | Pandas | Matplotlib",
    styles["CoverSubtitle"]
))
# Executive summary
new_page()

heading("1. Executive Summary")

body(
    "This report analyses the historical performance of Olist, "
    "a Brazilian e-commerce marketplace, using transactional data "
    "from 2016 to 2018. The analysis examines sales performance, "
    "customer purchasing behaviour, product categories, geographic "
    "markets, payment methods and delivery performance."
)

body(
    "The objective is to identify business opportunities and "
    "operational challenges through SQL-based analysis, supported "
    "by Python visualisations and data quality validation."
)

chart(
    "10_executive_overview.png",
    "Figure 1. Executive overview of marketplace performance."
)

subheading("Key Findings")

body(
    "<b>Sales growth:</b> Merchandise sales reached R$13.22 million "
    "across 96,478 delivered orders. Sales increased by 141.13% "
    "between January-August 2017 and the corresponding period "
    "in 2018."
)

body(
    "<b>Customer behaviour:</b> Only 3.00% of purchasing customers "
    "placed more than one delivered order during the observed "
    "period. The highest-spending customer quartile contributed "
    "62.53% of total merchandise sales."
)

body(
    "<b>Market concentration:</b> Sao Paulo accounted for 38.33% "
    "of merchandise sales, while Health and Beauty was the "
    "leading product category by sales value."
)

body(
    "<b>Operational performance:</b> 93.23% of evaluated orders "
    "were delivered on time. Late deliveries were associated "
    "with substantially lower customer satisfaction, with an "
    "average review score of 2.27 compared with 4.29 for "
    "on-time deliveries."
)

body(
    "<b>Business priorities:</b> The findings suggest opportunities "
    "to encourage repeat purchases, improve delivery reliability, "
    "strengthen customer engagement and investigate regional "
    "market expansion."
)
# Dataset overview
new_page()

heading("2. Dataset Overview")

body(
    "The analysis uses the Brazilian E-Commerce Public Dataset "
    "by Olist, available through Kaggle. The dataset contains "
    "anonymised transactional information covering customer "
    "orders, products, sellers, payments, reviews and geographic "
    "locations."
)

body(
    "The recorded order purchase period extends from "
    "4 September 2016 to 17 October 2018. The dataset was "
    "imported into a relational MySQL database named "
    "<b>uneeq_ecommerce</b>."
)

subheading("Database Structure")

table_data = [
    ["Table", "Records", "Description"],
    ["customers", "99,441", "Customer information"],
    ["orders", "99,441", "Order details and status"],
    ["order_items", "112,650", "Products and order values"],
    ["payments", "103,886", "Payment transactions"],
    ["reviews", "99,224", "Customer feedback"],
    ["products", "32,951", "Product attributes"],
    ["sellers", "3,095", "Seller information"],
    ["geolocation", "1,000,163", "Geographic coordinates"],
    ["category_translation", "71", "English category names"],
    ["Total", "1,550,922", "Imported records"]
]

dataset_table = Table(
    table_data,
    colWidths=[5.1 * cm, 3.1 * cm, 8.7 * cm],
    repeatRows=1
)

dataset_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTNAME", (0, 1), (-1, -1), "Helvetica"),
    ("FONTSIZE", (0, 0), (-1, -1), 10),
    ("TEXTCOLOR", (0, 1), (-1, -1), NAVY),
    ("ALIGN", (1, 1), (1, -1), "RIGHT"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 9),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
    ("ROWBACKGROUNDS", (0, 1), (-1, -2),
     [WHITE, LIGHT_GREY]),
    ("BACKGROUND", (0, -1), (-1, -1), LIGHT_BLUE),
    ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
    ("LINEBELOW", (0, -1), (-1, -1), 1, BLUE)
]))

story.append(dataset_table)

space(0.4)

body(
    "All nine tables were successfully imported with record "
    "counts matching the original CSV files. Six foreign key "
    "constraints were implemented following referential "
    "integrity validation."
)

subheading("Data Source")

body(
    '<link href="https://www.kaggle.com/datasets/olistbr/'
    'brazilian-ecommerce" color="#2563EB">'
    'Brazilian E-Commerce Public Dataset by Olist</link>'
)

body(
    "Source dataset licence: Creative Commons "
    "Attribution-NonCommercial-ShareAlike 4.0 International."
)


# Methodology
new_page()

heading("3. Methodology")

subheading("3.1 Data Preparation")

body(
    "The original CSV files were inspected to identify column "
    "structures, record counts, data types and potential "
    "import issues. Appropriate SQL data types, primary keys "
    "and composite keys were defined before importing the data."
)

body(
    "Python was used to convert the reviews and geolocation "
    "files into MySQL-compatible TSV files. This supported "
    "the preservation of multiline review comments and "
    "special characters during import."
)

subheading("3.2 Database Implementation")

body(
    "MySQL 8.0 was used to create and manage the relational "
    "database. Primary keys and foreign keys were implemented "
    "to maintain data integrity. Referential integrity was "
    "verified before applying foreign key constraints."
)

subheading("3.3 SQL Analysis")

body(
    "A total of 34 analytical SQL queries were developed, "
    "consisting of 28 business analysis queries and "
    "6 advanced analysis queries."
)

body(
    "The analysis applied joins, aggregate functions, "
    "conditional expressions, subqueries, common table "
    "expressions (CTEs) and window functions, including "
    "LAG(), DENSE_RANK(), NTILE() and cumulative SUM()."
)

subheading("3.4 Visualisation and Reporting")

body(
    "SQL query results were exported into 34 CSV files. "
    "Python, Pandas and Matplotlib were used to process "
    "the exported results and generate ten visualisations, "
    "including an executive KPI overview."
)

body(
    "ReportLab was used to generate this report. The SQL "
    "scripts, Python scripts and exported results support "
    "the reproducibility of the analysis."
)

subheading("3.5 Analytical Scope")

body(
    "Sales and purchasing behaviour metrics are based on "
    "delivered orders. Merchandise sales exclude freight "
    "charges and do not represent Olist's actual revenue "
    "or profit."
)

body(
    "Unique customers are identified using customer_unique_id "
    "rather than customer_id. Delivery performance is evaluated "
    "using valid delivery dates, while year-over-year sales "
    "growth compares January-August in both 2017 and 2018 "
    "to maintain comparable reporting periods."
)
# Data quality
new_page()

heading("4. Data Quality and Validation")

body(
    "Data quality checks were performed before conducting "
    "business analysis to assess completeness, uniqueness, "
    "referential integrity and consistency. The original "
    "records were preserved wherever possible to maintain "
    "data traceability."
)

subheading("4.1 Completeness and Uniqueness")

body(
    "All nine imported tables matched their original CSV "
    "record counts. The customers table contained 99,441 "
    "unique customer IDs representing 96,096 distinct "
    "customer identities."
)

body(
    "The products table contained 610 records with missing "
    "category and descriptive attributes. Two products "
    "had missing weight and dimensional information."
)

body(
    "All 99,224 review records contained valid review scores. "
    "However, 87,656 review titles and 58,247 review messages "
    "were missing. These values were preserved as missing "
    "rather than replaced with artificial information."
)

subheading("4.2 Duplicate Identifiers")

body(
    "The reviews table contained 98,410 distinct review IDs "
    "across 99,224 records. Repeated review IDs were retained "
    "because the same identifier could appear against "
    "different orders."
)

body(
    "The geolocation table contained 1,000,163 records "
    "representing 19,015 distinct postal code prefixes. "
    "Direct joins using these prefixes were avoided in "
    "sales calculations to prevent record multiplication."
)

subheading("4.3 Referential Integrity")

body(
    "Six relationship checks were performed across customers, "
    "orders, order items, products, sellers, payments and "
    "reviews. No unmatched foreign key references were "
    "identified in the relationships tested."
)

body(
    "Following successful validation, six foreign key "
    "constraints were implemented in MySQL."
)


new_page()

heading("4. Data Quality and Validation")

subheading("4.4 Transaction and Date Consistency")

body(
    "No negative payment values, invalid review scores "
    "or invalid merchandise and freight values were identified."
)

quality_data = [
    ["Quality issue", "Records", "Treatment"],
    ["Missing product categories", "610", "Retain as Unknown"],
    ["Repeated review IDs", "814*", "Preserve records"],
    ["Zero-value payments", "9", "Preserve records"],
    ["Zero credit card installments", "2", "Exclude from installment analysis"],
    ["Shipping before purchase", "166", "Flag date inconsistency"],
    ["Delivery before shipping", "23", "Flag date inconsistency"],
    ["Delivered orders without delivery date", "8", "Exclude from delivery KPIs"],
    ["Delivered order without payment", "1", "Exclude from payment-method analysis"]
]

quality_table_data = [quality_data[0]]

for row in quality_data[1:]:
    quality_table_data.append([
        Paragraph(row[0], styles["ReportBody"]),
        row[1],
        Paragraph(row[2], styles["ReportBody"])
    ])

quality_table = Table(
    quality_table_data,
    colWidths=[6.3 * cm, 2 * cm, 8.6 * cm],
    repeatRows=1
)

quality_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 10),
    ("ALIGN", (1, 1), (1, -1), "RIGHT"),
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1),
     [WHITE, LIGHT_GREY])
]))

story.append(quality_table)

space(0.3)

body(
    "*814 represents the number of review records in excess "
    "of the distinct review ID count, rather than the number "
    "of duplicated identifiers."
)

subheading("4.5 Data Cleaning Decisions")

body(
    "Missing product categories were grouped under Unknown "
    "where applicable. Missing review comments and product "
    "attributes were not imputed."
)

body(
    "Trailing carriage return characters were removed from "
    "English product category names. Geolocation coordinates "
    "were stored using DOUBLE data types to preserve their "
    "original precision as closely as possible."
)

body(
    "The delivered order without a corresponding payment "
    "record contained merchandise worth R$134.97 and freight "
    "charges of R$8.49. It was retained in sales analysis "
    "but excluded from payment-method calculations."
)

subheading("4.6 Validation Outcome")

body(
    "All nine tables were successfully imported with zero "
    "warnings in their final imports. Identified anomalies "
    "were documented and handled according to the requirements "
    "of each analytical metric, without unnecessary deletion "
    "of source records."
)
# Sales performance
new_page()

heading("5. Sales Performance")

body(
    "Olist recorded R$13,221,498.11 in merchandise sales "
    "across 96,478 delivered orders and 110,197 units sold. "
    "The average order value was R$137.04, excluding freight."
)

chart(
    "01_monthly_sales.png",
    "Figure 2. Monthly merchandise sales performance."
)

subheading("5.1 Monthly Sales Trends")

body(
    "Sales demonstrated substantial growth throughout 2017. "
    "November 2017 was the highest-performing month, "
    "generating R$987,765.37 across 7,289 delivered orders."
)

body(
    "Monthly merchandise sales remained above R$800,000 "
    "throughout January-August 2018, indicating a higher "
    "sales baseline compared with the previous year."
)

new_page()

heading("5. Sales Performance")

subheading("5.2 Year-over-Year Growth")

chart(
    "02_yoy_sales.png",
    "Figure 3. Comparable January-August sales growth."
)

body(
    "Merchandise sales increased from R$2.99 million "
    "during January-August 2017 to R$7.22 million "
    "during the corresponding period in 2018."
)

body(
    "Sales grew by 141.13%, delivered orders increased "
    "by 139.94%, and units sold increased by 141.85%."
)

body(
    "The average order value remained relatively stable, "
    "suggesting that growth was primarily driven by "
    "increased transaction volume rather than substantially "
    "higher spending per order."
)


# Product and geographic analysis
new_page()

heading("6. Product and Geographic Analysis")

subheading("6.1 Product Category Performance")

chart(
    "03_top_categories.png",
    "Figure 4. Top ten product categories by merchandise sales."
)

body(
    "Health and Beauty was the leading product category "
    "by merchandise sales, generating R$1.23 million "
    "and contributing 9.33% of total sales."
)

body(
    "Watches and Gifts ranked second by sales value, "
    "while Bed, Bath and Table achieved the highest "
    "sales volume with 10,953 units sold."
)

body(
    "The five leading categories contributed approximately "
    "39.83% of total merchandise sales. Differences between "
    "sales and volume rankings demonstrate the importance "
    "of evaluating both transaction value and product demand."
)

new_page()

heading("6. Product and Geographic Analysis")

subheading("6.2 Geographic Sales Performance")

chart(
    "04_geographic_sales.png",
    "Figure 5. Leading Brazilian regions by merchandise sales."
)

body(
    "Sao Paulo was the largest customer market, generating "
    "R$5.07 million in merchandise sales and accounting "
    "for 38.33% of total sales."
)

body(
    "Sao Paulo, Rio de Janeiro and Minas Gerais collectively "
    "contributed approximately 63.38% of merchandise sales, "
    "demonstrating significant geographic concentration."
)

subheading("6.3 Seller Performance")

body(
    "Of the 3,095 registered sellers, 2,970 recorded at "
    "least one delivered order during the observed period, "
    "representing a seller participation rate of 95.96%."
)

body(
    "Sellers located in Sao Paulo generated approximately "
    "64.36% of total merchandise sales. This concentration "
    "suggests an opportunity to investigate seller recruitment "
    "and distribution capacity in other regions."
)

subheading("6.4 Freight Performance")

body(
    "Average freight charges varied substantially across "
    "customer regions. Sao Paulo recorded an average freight "
    "charge of R$17.33 per delivered order, compared with "
    "R$48.84 in Paraiba."
)

body(
    "These differences warrant further investigation into "
    "shipping distances, seller locations and logistics "
    "arrangements. Recorded freight charges do not necessarily "
    "represent actual logistics costs."
)


# Customer analysis
new_page()

heading("7. Customer Analysis")

subheading("7.1 Customer Spending Segmentation")

chart(
    "05_customer_segmentation.png",
    "Figure 6. Merchandise sales contribution by customer quartile."
)

body(
    "Customers were divided into four approximately equal "
    "groups using the SQL NTILE() window function, based "
    "on their total historical merchandise spending."
)

body(
    "The highest-spending customer quartile contributed "
    "62.53% of merchandise sales, while the lowest-spending "
    "quartile contributed only 5.14%."
)

body(
    "The highest-spending segment recorded average customer "
    "spending of R$354.22, compared with R$29.10 in the "
    "lowest-spending segment."
)

body(
    "The two highest-spending segments collectively generated "
    "83.31% of merchandise sales, highlighting the importance "
    "of customer value segmentation."
)

new_page()

heading("7. Customer Analysis")

subheading("7.2 Customer Repeat Purchase Behaviour")

chart(
    "06_customer_retention.png",
    "Figure 7. Observed customer repeat purchase rate."
)

body(
    "Among 93,358 customers with delivered orders, "
    "90,557 completed only one order and 2,801 completed "
    "more than one order."
)

body(
    "The observed repeat purchase rate was 3.00%. "
    "This suggests an opportunity to investigate customer "
    "engagement, loyalty programmes and post-purchase "
    "marketing strategies."
)

body(
    "The highest-spending customer segment recorded a "
    "repeat purchase rate of 7.19%, compared with 0.43% "
    "in the lowest-spending segment."
)

body(
    "These results describe historical purchasing behaviour "
    "within the dataset. They do not establish permanent "
    "customer churn or predict future customer lifetime value."
)


# Payment analysis
new_page()

heading("8. Payment Analysis")

subheading("8.1 Payment Method Distribution")

chart(
    "07_payment_methods.png",
    "Figure 8. Distribution of recorded payment value."
)

body(
    "Total recorded payments associated with delivered "
    "orders amounted to R$15.42 million, including "
    "merchandise and freight-related amounts."
)

body(
    "Credit cards accounted for 78.46% of recorded payment "
    "value, followed by Boleto at 17.96%, vouchers at "
    "2.22% and debit cards at 1.35%."
)

body(
    "Approximately 66.8% of credit card payment records "
    "with valid positive installment counts involved "
    "more than one installment."
)

body(
    "Higher installment counts were generally associated "
    "with higher average payment values. However, this "
    "relationship does not establish that installment "
    "availability causes customers to spend more."
)

new_page()

heading("8. Payment Analysis")

subheading("8.2 Payment Reconciliation")

body(
    "Order-level merchandise and freight values were "
    "reconciled against recorded payments. Order items "
    "and payment records were aggregated separately "
    "before joining to prevent duplication."
)

reconciliation_data = [
    ["Status", "Orders", "Difference (BRL)"],
    ["Matched", "96,178", "-0.66"],
    ["Above expected", "260", "3,031.22"],
    ["Below expected", "39", "-199.08"],
    ["Missing payment", "1", "-143.46"],
    ["Total", "96,478", "2,688.02"]
]

reconciliation_table = Table(
    reconciliation_data,
    colWidths=[7 * cm, 4 * cm, 5.9 * cm],
    repeatRows=1
)

reconciliation_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), BLUE),
    ("TEXTCOLOR", (0, 0), (-1, 0), WHITE),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("FONTSIZE", (0, 0), (-1, -1), 10),
    ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
    ("TOPPADDING", (0, 0), (-1, -1), 10),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 10),
    ("ROWBACKGROUNDS", (0, 1), (-1, -2),
     [WHITE, LIGHT_GREY]),
    ("BACKGROUND", (0, -1), (-1, -1), LIGHT_BLUE),
    ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold")
]))

story.append(reconciliation_table)

space(0.5)

body(
    "A tolerance of R$0.01 was applied when classifying "
    "matched transactions. Approximately 99.69% of "
    "delivered orders were successfully reconciled "
    "within this tolerance."
)

body(
    "The remaining 300 orders contained payment differences "
    "or missing payment information."
)

body(
    "The net difference between recorded payments and "
    "expected merchandise plus freight values was "
    "R$2,688.02, representing approximately 0.0174% "
    "of the expected transaction value."
)

body(
    "These differences should be investigated through "
    "additional transaction documentation. The available "
    "dataset does not establish their underlying causes "
    "or indicate fraudulent activity."
)


# Operational performance
new_page()

heading("9. Operational Performance")

subheading("9.1 Delivery Performance")

chart(
    "08_delivery_performance.png",
    "Figure 9. Delivery punctuality and average delivery duration."
)

body(
    "Delivery performance was evaluated across 96,470 "
    "delivered orders with valid delivery dates. "
    "Eight delivered orders were excluded because "
    "their delivery dates were missing."
)

body(
    "A total of 89,936 orders arrived on or before their "
    "estimated delivery date, representing an on-time "
    "delivery rate of 93.23%."
)

body(
    "The average delivery duration was 12.54 days. "
    "Among the 6,534 late orders, the average delay "
    "was 10.62 days, with a maximum recorded delay "
    "of 188 days."
)

body(
    "Alagoas recorded the highest late delivery rate "
    "at 21.41%. Sao Paulo and Rio de Janeiro together "
    "accounted for approximately half of all late orders, "
    "highlighting the importance of evaluating both "
    "delay rates and absolute delay volumes."
)

new_page()

heading("9. Operational Performance")

subheading("9.2 Customer Satisfaction")

body(
    "Across 99,224 review records, the average review "
    "score was 4.09 out of 5. Positive reviews, defined "
    "as scores of 4 or 5, represented 77.07% of all "
    "review records."
)

chart(
    "09_delivery_satisfaction.png",
    "Figure 10. Customer satisfaction by delivery punctuality."
)

body(
    "On-time deliveries achieved an average review "
    "score of 4.29, compared with 2.27 for late deliveries."
)

body(
    "The positive review rate was 82.64% for on-time "
    "orders and 26.74% for late orders, representing "
    "a difference of 55.90 percentage points."
)

body(
    "Review scores were aggregated at order level before "
    "comparison to prevent orders with multiple reviews "
    "from receiving disproportionate weight."
)

body(
    "The findings demonstrate a strong association between "
    "delivery punctuality and customer satisfaction. "
    "However, additional analysis would be required "
    "to establish a causal relationship."
)


# Recommendations
new_page()

heading("10. Business Recommendations")

subheading("10.1 Strengthen Customer Retention")

body(
    "Investigate the low observed repeat purchase rate "
    "through customer feedback, cohort analysis and "
    "purchase history. Test loyalty incentives, personalised "
    "recommendations and post-purchase communication."
)

body(
    "<b>Suggested KPIs:</b> Repeat purchase rate, "
    "second-purchase conversion and customer purchase frequency."
)

subheading("10.2 Prioritise High-Value Customers")

body(
    "Develop targeted engagement strategies for high-spending "
    "customers, who account for a disproportionate share "
    "of merchandise sales. Evaluate campaign effectiveness "
    "before expanding investment."
)

body(
    "<b>Suggested KPIs:</b> Sales by customer segment, "
    "repeat purchase rate and incremental campaign sales."
)

subheading("10.3 Improve Delivery Reliability")

body(
    "Investigate regions with high late delivery rates "
    "and regions contributing the largest absolute number "
    "of delayed orders. Review seller dispatch performance, "
    "carrier arrangements and estimated delivery accuracy."
)

body(
    "<b>Suggested KPIs:</b> On-time delivery rate, "
    "average delay duration and customer review scores."
)

subheading("10.4 Evaluate Regional Expansion")

body(
    "Assess opportunities to recruit sellers outside "
    "Sao Paulo and improve regional product availability. "
    "Evaluate demand, freight charges and operational "
    "feasibility before committing to expansion."
)

body(
    "<b>Suggested KPIs:</b> Regional sales, active sellers, "
    "average freight charges and delivery duration."
)

new_page()

heading("10. Business Recommendations")

subheading("10.5 Optimise Product Category Strategy")

body(
    "Prioritise monitoring of leading product categories "
    "such as Health and Beauty, Watches and Gifts, "
    "and Bed, Bath and Table. Evaluate category performance "
    "using both merchandise sales and units sold."
)

body(
    "Product margins and inventory availability should "
    "be obtained before making profitability or "
    "inventory investment decisions."
)

body(
    "<b>Suggested KPIs:</b> Category sales growth, "
    "units sold and average merchandise value."
)

subheading("10.6 Maintain Payment Flexibility")

body(
    "Maintain reliable credit card and installment "
    "payment options while monitoring alternative "
    "payment methods and transaction performance."
)

body(
    "<b>Suggested KPIs:</b> Payment method share, "
    "average payment value and installment usage."
)

subheading("10.7 Strengthen Financial Data Controls")

body(
    "Implement periodic order-level reconciliation "
    "between merchandise values, freight charges "
    "and recorded payments. Investigate unmatched "
    "transactions using supporting documentation."
)

body(
    "<b>Suggested KPIs:</b> Reconciliation match rate, "
    "unmatched order count and absolute payment differences."
)

subheading("10.8 Establish Performance Monitoring")

body(
    "Use the developed SQL queries and visualisations "
    "as a foundation for recurring business performance "
    "reporting. Maintain consistent KPI definitions "
    "and documented data quality checks."
)


# Limitations and conclusion
new_page()

heading("11. Limitations and Conclusion")

subheading("11.1 Analytical Limitations")

body(
    "<b>Historical coverage:</b> The dataset covers "
    "2016-2018 and does not represent Olist's current "
    "marketplace performance."
)

body(
    "<b>Financial scope:</b> Merchandise sales and recorded "
    "payments do not establish platform revenue, profit, "
    "product margins or actual logistics costs."
)

body(
    "<b>Customer observation period:</b> The repeat purchase "
    "rate is limited to transactions captured within "
    "the dataset and does not establish permanent churn."
)

body(
    "<b>Incomplete information:</b> Missing product attributes, "
    "review comments, payment records and delivery dates "
    "limit certain analytical comparisons."
)

body(
    "<b>Product identification:</b> Products are identified "
    "using anonymised IDs rather than descriptive product names."
)

body(
    "<b>Causality:</b> Relationships between delivery "
    "punctuality, payment behaviour and customer satisfaction "
    "are observational and should not be interpreted "
    "as evidence of causation."
)

body(
    "<b>Customer segmentation:</b> Spending quartiles "
    "describe historical customer value and are not "
    "predictive customer lifetime value estimates."
)

subheading("11.2 Conclusion")

body(
    "The analysis demonstrates substantial historical "
    "marketplace growth, geographic sales concentration "
    "and strong dependence on a relatively small share "
    "of high-spending customers."
)

body(
    "Although delivery performance was generally strong, "
    "late deliveries were associated with substantially "
    "lower customer satisfaction. Customer repeat purchasing "
    "also emerged as an important area for further investigation."
)

body(
    "The combination of relational database implementation, "
    "data quality validation, advanced SQL techniques "
    "and Python visualisations provides a reproducible "
    "foundation for business performance analysis."
)


# References
new_page()

heading("12. References and Project Resources")

subheading("Dataset")

body(
    "Olist. Brazilian E-Commerce Public Dataset by Olist."
)

body(
    '<link href="https://www.kaggle.com/datasets/olistbr/'
    'brazilian-ecommerce" color="#2563EB">'
    'https://www.kaggle.com/datasets/olistbr/'
    'brazilian-ecommerce</link>'
)

body(
    "Dataset licence: Creative Commons "
    "Attribution-NonCommercial-ShareAlike 4.0 International."
)

subheading("Technical Documentation")

body(
    'MySQL 8.0 Reference Manual: '
    '<link href="https://dev.mysql.com/doc/refman/8.0/" '
    'color="#2563EB">dev.mysql.com/doc/refman/8.0/</link>'
)

body(
    'Pandas Documentation: '
    '<link href="https://pandas.pydata.org/docs/" '
    'color="#2563EB">pandas.pydata.org/docs/</link>'
)

body(
    'Matplotlib Documentation: '
    '<link href="https://matplotlib.org/stable/" '
    'color="#2563EB">matplotlib.org/stable/</link>'
)

body(
    'ReportLab Documentation: '
    '<link href="https://docs.reportlab.com/" '
    'color="#2563EB">docs.reportlab.com</link>'
)

subheading("Project Resources")

body(
    "SQL scripts: database creation, data import, "
    "quality validation, constraints, business analysis "
    "and advanced analysis."
)

body(
    "Python scripts: data preparation, result export, "
    "visualisation and report generation."
)

body(
    "Supporting outputs: SQL result files, 34 analytical "
    "CSV files and ten high-resolution visualisations."
)

space(1)

body(
    "<b>Prepared by:</b> Jomana Sherif"
)

body(
    "<b>Programme:</b> UneeQ Interns - Data Analysis "
    "Internship, Batch 36."
)

body(
    "<b>Project:</b> Task 1 - E-Commerce SQL Analysis."
)


# Generate PDF
doc.build(
    story,
    onFirstPage=page_footer,
    onLaterPages=page_footer
)

print(f"Report created: {output_file}")