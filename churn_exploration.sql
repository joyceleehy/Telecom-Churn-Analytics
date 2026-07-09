-- =========================================
-- Telecom Churn Analytics - SQL Exploration
-- =========================================

-- 1. Overall churn rate
-- WHY: Establishes the baseline KPI before breaking churn down by segment.
-- RESULT: 26.54% of customers churned (1,869 of 7,043) - a high rate for
-- a subscription business, confirming churn is a real problem worth solving.
SELECT 
    Churn,
    COUNT(*) AS customer_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM customers), 2) AS percentage
FROM customers
GROUP BY Churn;

-- 2. Churn rate by contract type
-- WHY: Contract type is one of the most commonly cited churn drivers in
-- telecom - customers with no long-term commitment can leave anytime.
-- RESULT: Month-to-month customers churn at 42.71%, vs only 2.83% for
-- two-year contracts - a ~15x difference. This is the strongest driver
-- found so far. Business implication: incentivize upgrades from
-- month-to-month to annual/two-year contracts (discounts, loyalty perks).
SELECT 
    Contract,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY Contract
ORDER BY churn_rate_pct DESC;

-- 3. Churn rate by payment method
-- WHY: Payment method can signal customer engagement/commitment level -
-- automatic payments are usually linked with more "locked in" customers.
-- RESULT: Electronic check churns at 45.29%, roughly 3x higher than
-- automatic payment methods (bank transfer 16.71%, credit card 15.24%).
-- Notably, manual mailed check (19.11%) is much closer to automatic
-- methods, so it's not simply "manual vs automatic" - electronic check
-- specifically stands out, possibly linked to more price-sensitive or
-- less-committed customers. Business implication: encourage switching
-- from electronic check to automatic payment as a retention lever.
SELECT 
    PaymentMethod,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY PaymentMethod
ORDER BY churn_rate_pct DESC;

-- 4. Churn rate by tenure group (cohort analysis)
-- WHY: Tenure is a classic churn signal - newer customers are typically
-- still "deciding" if the service is worth it, while long-tenured
-- customers have already proven their loyalty.
-- RESULT: New customers (0-12 months) churn at 47.44%, nearly 5x higher
-- than long-tenured customers (49+ months) at 9.51%. Churn risk drops
-- steadily and consistently the longer someone stays - the first year
-- is the highest-risk "onboarding cliff." Business implication: focus
-- retention efforts most heavily on customers in their first 12 months.
SELECT 
    CASE 
        WHEN tenure <= 12 THEN '0-12 months'
        WHEN tenure <= 24 THEN '13-24 months'
        WHEN tenure <= 48 THEN '25-48 months'
        ELSE '49+ months'
    END AS tenure_group,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY tenure_group
ORDER BY 
    CASE tenure_group
        WHEN '0-12 months' THEN 1
        WHEN '13-24 months' THEN 2
        WHEN '25-48 months' THEN 3
        ELSE 4
    END;

-- 5. Churn rate by internet service type
-- WHY: Internet service type often correlates with pricing tier and
-- customer expectations - fiber is the premium, higher-cost product.
-- RESULT: Fiber optic customers churn at 41.89%, nearly 6x higher than
-- customers with no internet service (7.4%), and over 2x DSL (18.96%).
-- Counterintuitive at first (fiber is "premium"), but likely explained
-- by fiber's higher monthly cost making customers more price-sensitive
-- and more likely to compare/switch providers. No-internet (phone-only)
-- customers are simpler, lower-engagement accounts with fewer reasons
-- to leave. Business implication: fiber customers need the most
-- proactive retention attention despite being the "premium" segment.
SELECT 
    InternetService,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY InternetService
ORDER BY churn_rate_pct DESC;

-- =========================================
-- SUMMARY OF KEY FINDINGS
-- =========================================
-- Four consistent churn drivers emerged from this exploration:
--   1. Contract type      - month-to-month churns ~15x more than 2-year
--   2. Payment method      - electronic check churns ~3x more than automatic
--   3. Tenure              - new customers (0-12mo) churn ~5x more than 49+mo
--   4. Internet service    - fiber optic churns ~6x more than no internet
-- These likely overlap (e.g. new customers may disproportionately be on
-- month-to-month contracts, and fiber customers on electronic check) -
-- this will be explored further with the machine learning model and
-- SHAP explainability in later steps.


-- 6. Churn rate by senior citizen status
-- WHY: Verifying a claim made by our AI agent (Step 6) that senior
-- citizens have a "slightly higher" churn rate - worth confirming
-- before trusting AI-generated insights in a business report.
-- RESULT: Senior citizens churn at 41.68%, nearly double the rate of
-- non-seniors (23.61%) - a legitimate, meaningful churn driver, and
-- notably stronger than the AI's "slightly higher" characterization.
-- Lesson: always verify AI-generated claims against the source data.
SELECT 
    SeniorCitizen,
    COUNT(*) AS total_customers,
    SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) AS churned_customers,
    ROUND(SUM(CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) AS churn_rate_pct
FROM customers
GROUP BY SeniorCitizen;