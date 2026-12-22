# M7 – AI Usage and Verification Report

## 1. AI Tools Used

- **Claude:** Used to support important business analysis, review analytical reasoning, and interpret key findings.
- **ChatGPT:** Used to support project planning, Python/Pandas coding, DuckDB SQL, debugging, Streamlit dashboard development, and report preparation.

Both tools were used as assistants. Their outputs were reviewed rather than accepted automatically.

## 2. How AI Supported the Project

AI assistance was used to:

- Break the project requirements into manageable tasks.
- Review the data-cleaning approach and business definitions.
- Support analysis of night-versus-day performance and unit economics.
- Review the free-delivery experiment and help interpret its business impact.
- Develop and troubleshoot Python, SQL, and dashboard code.
- Organise findings into the M1–M6 reports and the CFO memo.

## 3. How the Results Were Verified

The analysis was checked against the source datasets and through independent calculations:

1. **Data cleaning:** Checked row counts before and after removing duplicate orders and test orders. Confirmed that duplicate order IDs were no longer present in the cleaned dataset.
2. **Business metrics:** Compared important Python/Pandas results with DuckDB SQL outputs, including delivered orders, city-wise net GMV, night-order share, AOV, on-time delivery, repeat rate, and refund rate.
3. **Unit economics:** Checked the revenue and cost components, including rider costs, packaging costs, and fixed night-store costs. Reviewed the store-night allocation so fixed costs were not confused with variable experiment-level contribution.
4. **Experiment analysis:** Kept one observation per assigned customer, including customers with zero night orders. Checked group sizes, order counts, conversion, average orders per assigned user, confidence intervals, and p-values.
5. **Dashboard:** Ran the Streamlit dashboard and changed the city, hour-band, week, and experiment-group filters to confirm that the displayed results responded to the selections.

## 4. Example of an AI Suggestion That Was Not Used

During the experiment analysis, an initial suggestion was to calculate statistical significance from an aggregated experiment summary containing only one summary row for each group.

**Why it was unsuitable:** A statistical test such as a t-test needs customer-level observations to estimate variation within each experiment group. Using only two group-level summary rows would not provide valid customer-level variation and could produce an invalid significance result.

**What was done instead:** The analysis was rebuilt at customer level. Each assigned customer was retained, including customers with zero night orders. Night-order counts and contribution were then calculated per customer before running the statistical tests.

This produced a more appropriate comparison between the free-delivery and control groups.

## 5. Limitations and Responsible Use

- AI-generated explanations, code, and recommendations were reviewed before being included in the project.
- Statistical results were interpreted alongside business impact, not by p-values alone.
- The observed reduction in weekly experiment lift may indicate a novelty effect, but the available data does not prove that novelty caused the decline.
- The experiment covered the available study period and should not be treated as proof that the same effect will continue indefinitely.
- The final business recommendation was based on the verified analysis and its limitations.

## 6. Conclusion

Claude and ChatGPT supported the project in analysis, coding, interpretation, debugging, and documentation. The final figures and conclusions were checked against the project data using Python, Pandas, and DuckDB, and the dashboard was tested. AI tools supported the work, while responsibility for validating the analysis and final conclusions remained with the analyst.
