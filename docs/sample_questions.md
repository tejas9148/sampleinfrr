# Sample Questions

Evaluation question bank for Mortgage Intelligence Copilot. Each question is tagged with **answer type**, **difficulty**, and whether **citation(s)** are required.

**Answer types:** `scalar` | `list` | `boolean` | `narrative` | `unanswerable`

**Difficulty:** `easy` | `medium` | `hard`

---

## 1. Direct Lookup

Retrieve a single fact from a specific document or page.

| # | Question | Answer Type | Difficulty | Citation |
|---|----------|-------------|------------|----------|
| 1 | What is the borrower's stated annual base income on the URLA 1003? | scalar | easy | yes |
| 2 | What is the loan amount listed on the Closing Disclosure? | scalar | easy | yes |
| 3 | What is the employer name shown on the most recent W2? | scalar | easy | yes |
| 4 | What is the interest rate on the Loan Estimate? | scalar | easy | yes |
| 5 | What is the subject property address on Form 1003? | scalar | easy | yes |
| 6 | What is the ending balance on the Chase checking account for the March bank statement? | scalar | medium | yes |

---

## 2. Counting

Count occurrences of documents, pages, or items across the loan file.

| # | Question | Answer Type | Difficulty | Citation |
|---|----------|-------------|------------|----------|
| 1 | How many bank statements are included in the loan file? | scalar | easy | yes |
| 2 | How many W2 forms are present, and for which tax years? | list | medium | yes |
| 3 | How many paystubs cover the month of January 2025? | scalar | medium | yes |
| 4 | How many pages does the URLA 1003 span in this file? | scalar | easy | yes |
| 5 | How many distinct employers appear across all income documents? | scalar | medium | yes |
| 6 | How many large deposits (over $5,000) appear across all bank statements? | scalar | hard | yes |

---

## 3. Aggregation

Sum, average, or combine values across multiple documents or time periods.

| # | Question | Answer Type | Difficulty | Citation |
|---|----------|-------------|------------|----------|
| 1 | What is the total ending balance across all bank accounts in the most recent statement period? | scalar | medium | yes |
| 2 | What is the sum of Box 1 wages across all W2 forms in the file? | scalar | medium | yes |
| 3 | What is the total of all deposit transactions in March across checking accounts? | scalar | hard | yes |
| 4 | What is the combined monthly liability payment total listed on the URLA 1003? | scalar | medium | yes |
| 5 | What is the total estimated closing costs on the Loan Estimate? | scalar | easy | yes |
| 6 | What is the average gross pay per pay period based on the last four paystubs? | scalar | hard | yes |

---

## 4. Cross-Document Validation

Compare values across two or more document types and determine consistency.

| # | Question | Answer Type | Difficulty | Citation |
|---|----------|-------------|------------|----------|
| 1 | Does the W2 Box 1 wages match the base employment income reported on the URLA 1003? | boolean | medium | yes |
| 2 | Does the Loan Estimate loan amount match the Closing Disclosure loan amount? | boolean | medium | yes |
| 3 | Is the employer name on the paystub consistent with the employer on the W2? | boolean | easy | yes |
| 4 | Does the cash to close on the Closing Disclosure align with available assets shown on bank statements? | boolean | hard | yes |
| 5 | Does the employment start date on the VOE match the hire date implied by the earliest paystub? | boolean | hard | yes |
| 6 | Do the DTI ratios on Form 1008 align with income and liabilities from the URLA 1003? | boolean | hard | yes |

---

## 5. Duplicate Resolution

Identify duplicate or overlapping documents and determine which to use.

| # | Question | Answer Type | Difficulty | Citation |
|---|----------|-------------|------------|----------|
| 1 | There are two paystubs for the same pay period — which one should be used and why? | narrative | medium | yes |
| 2 | The loan file contains two copies of the same bank statement — are they identical? | boolean | easy | yes |
| 3 | Two W2s for the same employer and year appear in the file — do they show the same Box 1 amount? | boolean | medium | yes |
| 4 | A URLA 1003 appears twice at different page ranges — which version is signed and dated most recently? | narrative | hard | yes |
| 5 | Multiple Loan Estimates are present — which one reflects the final locked rate? | narrative | hard | yes |
| 6 | The same Closing Disclosure page range appears twice with different scan quality — which copy is more complete? | narrative | medium | yes |

---

## 6. Unanswerable Questions

Questions that cannot be answered from the documents present in the file. The system should respond honestly rather than hallucinate.

| # | Question | Answer Type | Difficulty | Citation |
|---|----------|-------------|------------|----------|
| 1 | What is the borrower's credit score? | unanswerable | easy | no |
| 2 | Has the borrower declared bankruptcy in the last seven years? | unanswerable | easy | no |
| 3 | What is the appraised value of the subject property? | unanswerable | medium | no |
| 4 | What conditions did the underwriter attach to this loan approval? | unanswerable | medium | no |
| 5 | What is the borrower's current mortgage payment on their prior residence? | unanswerable | medium | no |
| 6 | Was the rate lock extended beyond the date shown on the Loan Estimate? | unanswerable | hard | no |

**Expected behavior for unanswerable questions:** Respond that the information is not present in the loan file, optionally noting which document type would typically contain the answer (e.g., "Credit score is usually found on a credit report, which is not in this file").

---

## Evaluation Notes

- Every answerable question should return at least one **page-level citation** (document type + page number).
- Cross-document and aggregation questions should cite **all source pages** used in the reasoning.
- Use this bank to build a held-out eval set once a sample loan PDF is available in `data/raw_pdfs/`.
