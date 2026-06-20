# Mortgage Document Types

Reference guide for document types commonly found in 100+ page mortgage loan files. Use this during dataset reconnaissance to label pages, plan extraction schemas, and identify cross-validation pairs.

---

## URLA 1003 (Uniform Residential Loan Application)

**Purpose:** Primary borrower application capturing personal, financial, and property information used to originate and underwrite the loan.

**Typical page count:** 5–9 pages (may include addenda)

**Key fields:**
- Borrower name, SSN (often redacted), date of birth, marital status
- Current and former addresses
- Employment history and stated income (base, overtime, bonus, other)
- Assets (bank accounts, retirement, other)
- Liabilities (credit cards, auto loans, student loans)
- Subject property address, occupancy type, purchase/refinance purpose
- Loan amount, property value, down payment source

**Cross-validation partners:** W2, Paystub, Bank Statement, Tax Return, Employment Verification, Loan Estimate, Closing Disclosure

---

## Form 1008 (Uniform Underwriting and Transmittal Summary)

**Purpose:** Underwriter-facing summary that consolidates loan data, AUS (Automated Underwriting System) results, and the final underwriting recommendation.

**Typical page count:** 1–2 pages

**Key fields:**
- LTV, CLTV, HCLTV ratios
- Credit score used for decision (if present)
- AUS recommendation (Approve/Eligible, Refer, etc.)
- Debt-to-income (DTI) ratios — front-end and back-end
- Income and asset totals as entered by underwriter
- Property type, occupancy, loan purpose
- Underwriter name, decision date, conditions summary

**Cross-validation partners:** URLA 1003, Loan Estimate, Closing Disclosure, W2, Paystub

---

## Closing Disclosure (CD)

**Purpose:** Final TRID disclosure provided to the borrower at least three business days before closing. Shows actual loan terms, closing costs, and cash required at closing.

**Typical page count:** 5 pages (standard form)

**Key fields:**
- Loan amount, interest rate, monthly P&I payment
- APR, finance charge, total of payments
- Closing costs by category (origination, services, taxes, prepaids)
- Cash to close / funds from borrower
- Seller credits, lender credits
- Escrow account details
- Loan type (Conventional, FHA, VA, etc.)

**Cross-validation partners:** Loan Estimate, URLA 1003, Form 1008

---

## Loan Estimate (LE)

**Purpose:** Initial TRID disclosure provided within three business days of application. Gives estimated loan terms and closing costs for comparison against the Closing Disclosure.

**Typical page count:** 3 pages (standard form)

**Key fields:**
- Estimated loan amount, interest rate, monthly payment
- Estimated closing costs and cash to close
- Rate lock expiration date (if locked)
- Prepayment penalty indicator
- APR (estimated)
- Loan product description

**Cross-validation partners:** Closing Disclosure, URLA 1003

---

## W2 (Wage and Tax Statement)

**Purpose:** IRS form issued by employer reporting annual wages and tax withholdings. Used to verify employment income for salaried borrowers.

**Typical page count:** 1 page per employer per tax year (often 2 copies per page)

**Key fields:**
- Employee name and address
- Employer name, address, and EIN
- Box 1 — Wages, tips, other compensation
- Box 2 — Federal income tax withheld
- Box 3–6 — Social Security and Medicare wages/taxes
- Tax year

**Cross-validation partners:** URLA 1003, Paystub, Tax Return, Employment Verification

---

## Paystub

**Purpose:** Recent earnings statement from employer confirming current pay rate, YTD totals, and deductions. Used to verify income continuity and calculate qualifying income.

**Typical page count:** 1–2 pages per pay period

**Key fields:**
- Employee name and employer name
- Pay period start and end dates, pay date
- Gross pay (regular, overtime, bonus)
- Net pay
- YTD gross and net totals
- Deductions (taxes, 401k, health insurance)
- Pay frequency (weekly, biweekly, semi-monthly, monthly)

**Cross-validation partners:** W2, URLA 1003, Employment Verification

---

## Bank Statement

**Purpose:** Monthly account statement from a financial institution. Used to verify assets, source of funds, and large deposits.

**Typical page count:** 2–8 pages per account per statement period

**Key fields:**
- Account holder name(s)
- Account number (often partially redacted)
- Statement period (start and end dates)
- Beginning and ending balances
- Transaction list (deposits, withdrawals, debits, credits)
- Large or unusual deposits (flagged for sourcing)

**Cross-validation partners:** URLA 1003 (assets section), Closing Disclosure (cash to close sourcing)

---

## Tax Return (Form 1040 and Schedules)

**Purpose:** Federal (and sometimes state) income tax filing. Used to verify self-employment income, rental income, and income not fully captured on W2s.

**Typical page count:** 5–50+ pages depending on schedules (C, E, K-1, etc.)

**Key fields:**
- Filing status, dependents
- Adjusted Gross Income (AGI) — Line 11 (1040)
- Total income, taxable income, total tax
- Schedule C — Self-employment net profit
- Schedule E — Rental income and expenses
- W2 income as reported on 1040
- Tax year

**Cross-validation partners:** W2, URLA 1003, Paystub (for employed borrowers)

---

## Employment Verification (VOE / Written VOE)

**Purpose:** Third-party or employer-provided confirmation of employment status, job title, dates of employment, and compensation. May be a form, letter, or third-party report (e.g., Work Number).

**Typical page count:** 1–3 pages

**Key fields:**
- Employee name
- Employer name and contact
- Job title / position
- Date of hire and (if applicable) termination date
- Employment status (active, on leave, terminated)
- Base salary or hourly rate
- Probability of continued employment (if stated)

**Cross-validation partners:** W2, Paystub, URLA 1003, Form 1008

---

## Reconnaissance Checklist

When reviewing a loan file PDF, record for each detected document:

1. Document type (from list above)
2. Page range (start–end)
3. Borrower name(s) visible on document
4. Date or period covered
5. Whether a duplicate of the same type/period exists elsewhere in the file
6. OCR quality issues (scanned sideways, truncated, redacted fields)

See [sample_questions.md](sample_questions.md) for question categories that exercise these document types.
