# Tab 2

# **Product Overview: WhatsApp Tax Assistant**

## **1\. Executive Summary**

The **WhatsApp Tax Assistant** is an AI-powered conversational agent designed to simplify personal and small business tax management in Nigeria. By leveraging the ubiquity of WhatsApp, the product removes the friction of complex tax software, allowing users to track income and expenses in real-time and receive automated, accurate tax liability reports.

## **2\. The Problem**

Tax compliance in Nigeria is often seen as complex, intimidating, and time-consuming.

* **Manual Tracking:** Most individuals and small business owners do not keep consistent records of tax-deductible expenses.  
* **Knowledge Gap:** Users often don't understand the **Nigeria Tax Act (NTA) 2025** reforms, such as the ₦800k threshold or the shift from CRA to Rent Relief.  
* **Accessibility:** Professional tax consultancy is expensive, and most tax software requires a learning curve.

## **3\. The Solution**

A "zero-interface" bot that lives where users already communicate.

* **Conversational Record-Keeping:** "I just spent 15k on diesel for the office generator" — the bot parses this, categorizes it, and marks it as tax-deductible.  
* **Automated Profiling:** A one-time onboarding flow captures pension, NHF, residency, and **annual rent** details to build a precise tax profile.  
* **Instant Reporting:** At the end of the month, users receive a professional breakdown of their Gross Income, Reliefs, Tax Payable, and Net Take-home.

## **4\. Tax Calculation Methodology (NTA 2025 Standards)**

The assistant applies the progressive tax regime mandated by the Nigeria Tax Act 2025 (effective Jan 1, 2026).

### **Current Nigerian Personal Income Tax Bands**

| Annual Taxable Income (₦) | Tax Rate (%) |
| :---- | :---- |
| First 800,000 | 0% (Tax-Free) |
| Next 2,200,000 | 15% |
| Next 9,000,000 | 18% |
| Next 13,000,000 | 21% |
| Next 25,000,000 | 23% |
| Above 50,000,000 | 25% |

### **Statutory Reliefs & Deductions:**

* **Rent Relief:** 20% of annual rent paid, capped at ₦500,000 (replaces the old CRA).  
* **Tax Exempts:** Contributions to Pension (min 8%), NHF (2.5%), and Life Insurance premiums remain deductible.  
* **Threshold:** Any individual earning ₦800,000 or less annually pays **zero** income tax.

## **5\. Key Value Propositions**

* **Ease of Use:** No new apps to download or passwords to remember.  
* **Compliance:** Built-in logic for the latest NTA 2025 standards.  
* **Financial Clarity:** Empowers users to see exactly how their Rent Relief and Pension impact their final tax bill.  
* **Affordability:** At ₦5,000/month, it provides high-level tax intelligence for the price of a few meals.

## **6\. Target Audience**

1. **Freelancers & Remote Workers:** Tracking deductible business expenses and managing worldwide income (taxable under NTA 2025).  
2. **Small Business Owners:** Streamlining records to qualify for NTA 2025 small business exemptions (turnover \< ₦50m).  
3. **Salaried Professionals:** Optimizing tax take-home via accurate rent and pension declarations.

## **7\. Revenue Model**

* **Subscription-Based:** A flat fee of **₦5,000 per month**.  
* **Pay-to-View:** Users can record transactions for free, but must have an active subscription to generate and view the Monthly Tax Report.  
* **Payment Integration:** Seamless renewal via **Paystack**.

**Disclaimer:** The WhatsApp Tax Assistant provides estimates based on current tax laws. It is intended for planning purposes and does not replace the advice of a certified tax professional.

# Tab 1

# **WhatsApp Tax Bot MVP – Full Implementation Guide (NTA 2025\)**

This guide provides a comprehensive technical blueprint for building a WhatsApp-based tax assistant compliant with the **Nigeria Tax Act (NTA) 2025**.

## **1\. System Architecture & Tech Stack**

The solution utilizes a serverless-first approach for scalability and rapid iteration.

* **Communication Layer:** Twilio API for WhatsApp (Sandbox for dev, Business API for prod).  
* **Backend Framework:** FastAPI (Python 3.10+) hosted on Render/AWS App Runner.  
* **NLP Engine:** OpenAI GPT-4o-mini via openai SDK for transaction parsing.  
* **Database:** Supabase (PostgreSQL) for user profiles and transaction history.  
* **Session/State Management:** Redis (Upstash) for tracking onboarding and multi-turn conversations.  
* **Payments:** Paystack API for ₦5,000 monthly subscription management.

## **2\. Database Schema (Supabase/PostgreSQL)**

### **profiles Table**

Stores the persistent tax profile needed for NTA 2025 calculations.

| Column | Type | Description |
| :---- | :---- | :---- |
| id | UUID | Primary Key |
| phone\_number | VARCHAR | Unique WhatsApp ID (e.g., whatsapp:+234...) |
| full\_name | VARCHAR | User's legal name |
| email | VARCHAR | Required for Paystack billing |
| annual\_rent | NUMERIC | Base for Rent Relief (Capped at ₦500k) |
| pension\_monthly | NUMERIC | Mandatory deduction |
| nhf\_monthly | NUMERIC | National Housing Fund deduction |
| onboarding\_step | VARCHAR | Current state in the setup flow |
| sub\_expiry | TIMESTAMP | Subscription end date |

### 

### **transactions Table**

| Column | Type | Description |
| :---- | :---- | :---- |
| user\_id | UUID | Foreign Key to profiles.id |
| amount | NUMERIC | Transaction value |
| category | VARCHAR | e.g., "Salary", "Fuel", "Rent" |
| entry\_type | VARCHAR | "income" or "expense" |
| is\_deductible | BOOLEAN | Determined by OpenAI based on business context |
| created\_at | TIMESTAMP | Auto-generated |

## **3\. The Onboarding State Machine (Redis)**

To ensure the bot is "Tax Ready," it must complete a mandatory multi-turn conversation.

1. **Welcome:** Introduction \+ Request Name.  
2. **Rent Status:** Ask "Do you pay rent? (Yes/No)".  
3. **Rent Amount:** If Yes, "What is your total annual rent? (Needed for NTA 2025 Relief)".  
4. **Deductions:** "What is your monthly Pension and NHF contribution?"  
5. **Completion:** Update onboarding\_step to COMPLETED and move user to IDLE state.

## **4\. NLP Transaction Parsing (OpenAI)**

Use a structured prompt to convert natural language into JSON.

**System Prompt Example:**

"You are a tax assistant. Extract the amount, category, and entry type from the user's message. Determine if an expense is a legitimate business expense deductible under Nigerian Law. Return ONLY JSON."

**Input:** *"Just paid 20k for office internet"* **Output:**

{

  "amount": 20000,

  "category": "Utilities",

  "type": "expense",

  "is\_deductible": true

}

## **5\. NTA 2025 Tax Calculation Logic**

The "Tax Engine" module should implement this specific order of operations. Note that NTA 2025 thresholds are annual; for monthly reports, we use the 1/12th equivalent.

### **Step 1: Calculate Gross Monthly Income**

Gross \= Sum(Monthly Incomes)

### **Step 2: Calculate Monthly Reliefs & Exemptions**

* **Statutory Deductions:** Pension \+ NHF \+ Life Insurance.  
* **NTA 2025 Rent Relief:** min(0.20 \* annual\_rent, 500000\) / 12\.  
* **Total Monthly Deductions:** Statutory \+ Rent Relief.

### **Step 3: Compute Monthly Taxable Income**

Taxable\_Income \= Gross \- Total\_Monthly\_Deductions

### **Step 4: Apply Monthly NTA 2025 Bands (Explicit Table)**

| Band | Annual Range (₦) | Monthly Range (₦) | Rate |
| :---- | :---- | :---- | :---- |
| **1 (Tax-Free)** | First 800,000 | First 66,667 | **0%** |
| **2** | Next 2,200,000 | Next 183,333 | **15%** |
| **3** | Next 9,000,000 | Next 750,000 | **18%** |
| **4** | Next 13,000,000 | Next 1,083,333 | **21%** |
| **5** | Next 25,000,000 | Next 2,083,333 | **23%** |
| **6** | Above 50,000,000 | Remaining Balance | **25%** |

## **6\. Billing Implementation (Paystack)**

We bill **₦5,000** for a 30-day "Report Access" window.

### **Payment Initialization**

When the user sends "Report":

1. Check sub\_expiry in Supabase.  
2. If now() \> sub\_expiry:  
   * Call Paystack transaction/initialize.  
   * Pass phone\_number in metadata.  
   * Send the short URL to WhatsApp.

### **Webhook Handling**

Create a /paystack/webhook endpoint:

* Verify Paystack signature.  
* If event \== "charge.success":  
  * Identify user via metadata.  
  * Update sub\_expiry to now() \+ 30 days.  
  * Send a "Payment Successful\! Reply 'Report' to see your data" message via Twilio.

## **7\. Monthly Tax Report Samples**

The bot provides explicit breakdowns for different income levels to demonstrate how the progressive NTA 2025 bands are applied.

### **Sample A: Low Income (Threshold Case)**

* **Monthly Gross:** ₦65,000  
* **Status:** Below the ₦66,667 monthly threshold.

📊 \*TAX REPORT: March 2026\*

\---------------------------

💰 Total Income: ₦65,000

📉 Deductions: ₦0

\---------------------------

📑 Taxable Income: ₦65,000

🛡️ \*NTA 2025 Band Breakdown:\*

\- First ₦66,667: 0% \= ₦0

\---------------------------

💸 \*Total Estimated Tax: ₦0\*

💵 \*Net Take-Home: ₦65,000\*

\---------------------------

\_No tax due as income is within the ₦800k annual tax-free threshold.\_

### **Sample B: Mid Income (Multi-Band Case)**

* **Monthly Gross:** ₦750,000  
* **Logic:** Spans Band 1, Band 2, and starts Band 3\.

📊 \*TAX REPORT: March 2026\*

\---------------------------

💰 Total Income: ₦750,000

📉 Deductions: ₦45,000 (Pension/NHF)

🏠 Rent Relief: ₦41,667 (NTA 2025\)

\---------------------------

📑 Taxable Income: ₦663,333

\---------------------------

🛡️ \*NTA 2025 Band Breakdown:\*

\- First ₦66,667: 0% \= ₦0

\- Next ₦183,333: 15% \= ₦27,500

\- Remaining ₦413,333: 18% \= ₦74,400

\---------------------------

💸 \*Total Estimated Tax: ₦101,900\*

💵 \*Net Take-Home: ₦603,100\*

\---------------------------

\_Calculated per NTA 2025 Standards.\_

### **Sample C: High Income (Top Tier Case)**

* **Monthly Gross:** ₦5,000,000  
* **Logic:** Rapidly traverses lower bands into the 23-25% range.

📊 \*TAX REPORT: March 2026\*

\---------------------------

💰 Total Income: ₦5,000,000

📉 Deductions: ₦150,000 (Pension/NHF)

🏠 Rent Relief: ₦41,667 (Monthly Cap)

\---------------------------

📑 Taxable Income: ₦4,808,333

\---------------------------

🛡️ \*NTA 2025 Band Breakdown:\*

\- First ₦66,667: 0% \= ₦0

\- Next ₦183,333: 15% \= ₦27,500

\- Next ₦750,000: 18% \= ₦135,000

\- Next ₦1,083,333: 21% \= ₦227,500

\- Next ₦2,083,333: 23% \= ₦479,166

\- Remaining ₦641,667: 25% \= ₦160,417

\---------------------------

💸 \*Total Estimated Tax: ₦1,029,583\*

💵 \*Net Take-Home: ₦3,820,417\*

\---------------------------

\_Calculated per NTA 2025 Standards.\_

## **8\. Deployment & Compliance**

* **Security:** Use X-Twilio-Signature to prevent spoofing.  
* **Privacy:** All financial data in Supabase should be encrypted at rest.  
* **Modular Logic:** Keep the Tax Engine in a separate tax\_laws.py file to allow for easy updates when FIRS issues new circulars.

