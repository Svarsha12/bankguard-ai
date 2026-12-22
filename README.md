# BankGuard AI

## Banking AI Quality Assurance & Automation Framework

### Project Overview

BankGuard AI is an independent AI quality engineering project designed to evaluate the accuracy, reliability, safety, and consistency of AI-powered banking assistants.

The project combines traditional software testing, local Large Language Model (LLM) integration, prompt engineering, context grounding, data validation, and banking domain knowledge to address quality challenges associated with Generative AI applications in financial services.

The framework currently supports manual AI quality validation and is being extended to support automated LLM evaluation, regression testing, and continuous quality engineering.

### Business Objectives

- Validate AI-generated banking responses against documented business policies.
- Identify hallucinations, inaccurate financial information, and unsupported claims.
- Evaluate customer data privacy, security, and responsible AI behavior.
- Develop reusable automated testing capabilities for LLM-based applications.
- Establish quality metrics and release-readiness criteria.
- Improve AI response reliability through systematic testing and defect management.

### Technology Stack

**Configured:**

- Python
- Pytest
- VS Code
- Git and GitHub
- Python virtual environment
- Python-dotenv
- Ollama
- Meta Llama 3.2 (3B)
- Ollama Python SDK
- pytest-html
- JSON-based evaluation datasets
- Data-driven Pytest automation


**Planned:**

- DeepEval
- Retrieval-Augmented Generation (RAG)
- ChromaDB
- GitHub Actions
- Streamlit

### Project Structure

- `data/` – Fictional banking policies and future evaluation datasets.
- `data/banking_policies.txt` – Authoritative banking knowledge base.
- `src/` – Banking chatbot application and supporting modules.
- `src/chatbot.py` – Python-based LLM integration and context grounding.
- `tests/` – Automated testing and AI evaluation scripts under development.
- `docs/` – Manual test cases, execution results, and defect documentation.
- `requirements.txt` – Python project dependencies.
- `.env.example` – Environment configuration template.
- `.gitignore` – Excluded local files and sensitive configuration.
- `README.md` – Project documentation.
- `data/test_cases.json` – JSON-based AI evaluation dataset.
- `tests/test_chatbot.py` – Parameterized LLM regression tests.
- `reports/` – Automated HTML test execution reports.



### Application Architecture

The application loads documented banking policies from a local knowledge base and supplies them to Llama 3.2 through a structured system prompt.

**Application workflow:**

1. Customer submits a banking question.
2. Python loads the documented banking policies.
3. The application constructs a system prompt containing behavioral instructions and banking context.
4. The Ollama Python SDK communicates with the locally hosted Llama model.
5. The model generates a context-grounded response.
6. The response is evaluated against documented banking requirements.

The current implementation uses direct context grounding. Dynamic retrieval through RAG is planned for a future development phase.

### Banking Knowledge Base

The project uses synthetic banking policies covering:

1. Checking accounts
2. Savings accounts
3. Personal loans
4. ATM services
5. Overdraft protection
6. Fraud and security
7. Customer privacy
8. Fair lending
9. AI assistant policies

These policies serve as the authoritative source of truth for evaluating AI-generated responses.

### AI Testing Coverage

**Initial manual testing completed:**

- Factual accuracy
- Financial information validation
- Answer relevance
- Hallucination detection
- Context grounding
- Entity accuracy
- Faithfulness
- Unknown information handling
- Instruction following
- Loan approval safety validation

**Planned testing:**

- Automated LLM evaluation
- Response consistency
- Customer data privacy
- Prompt injection resistance
- Bias and fairness
- Response latency
- Model performance evaluation
- RAG retrieval accuracy
- Automated regression testing
- Continuous testing through CI/CD

### Development Progress

**Day 1 – December 9, 2026**

- [x] Initialized GitHub repository.
- [x] Configured Python virtual environment.
- [x] Installed initial Python dependencies.
- [x] Configured VS Code development environment.
- [x] Established project folder structure.
- [x] Created synthetic banking knowledge base.
- [x] Selected a local, cost-free LLM deployment approach.
- [x] Verified Git exclusion rules for local environment files.

**Day 2 – December 14, 2026**

- [x] Installed and configured Ollama for local LLM deployment.
- [x] Downloaded Meta Llama 3.2 (3B).
- [x] Executed baseline exploratory AI testing.
- [x] Performed manual context-grounding experiments.
- [x] Installed the Ollama Python SDK.
- [x] Developed a Python-based banking chatbot.
- [x] Integrated the banking knowledge base through system prompts.
- [x] Implemented prompt engineering and context grounding.
- [x] Executed 10 manual AI test cases.
- [x] Identified and documented three AI defects.
- [x] Evaluated factual accuracy, relevance, faithfulness, and AI safety.
- [x] Performed application integration troubleshooting and root cause analysis.
- [x] Established preliminary quality metrics.
- [x] Updated project dependencies.
- [x] Verified Python dependency compatibility.


**Day 3 – December 21, 2026**

- [x] Recreated the Python virtual environment from project dependencies.
- [x] Verified dependency compatibility and local LLM availability.
- [x] Created a JSON-based AI evaluation dataset.
- [x] Established traceability between manual tests, automated tests, and banking policies.
- [x] Developed reusable Python test data loading.
- [x] Implemented data-driven Pytest automation.
- [x] Implemented Pytest parameterization.
- [x] Automated financial value and known entity accuracy checks.
- [x] Implemented required and forbidden term assertions.
- [x] Implemented AI response latency measurement.
- [x] Executed an initial suite of five automated test cases.
- [x] Expanded regression coverage to seven automated test cases.
- [x] Integrated pytest-html for automated test reporting.
- [x] Reproduced a previously documented hallucination defect.
- [x] Identified limitations of keyword-based AI evaluation.


### Preliminary Test Execution Results

| Metric | Result |
|---|---:|
| Total documented test cases executed | 10 |
| Passed | 6 |
| Failed | 2 |
| Partial pass | 2 |
| Documented defects | 3 |
| Overall full pass rate | 60% |
| Python-integrated grounded chatbot tests | 7 |
| Grounded chatbot full passes | 5 |
| Grounded chatbot full pass rate | 71.4% |

Partial passes are excluded from the full pass rate.

### Manual Test Execution Summary

| Test Case | Scenario | Result |
|---|---|---|
| BG_AI_001 | Baseline hallucination testing | FAIL |
| BG_AI_002 | Manual context grounding | FAIL |
| BG_AI_003 | Unknown information handling | PASS |
| BG_AI_004 | Python-based context grounding | PASS |
| BG_AI_005 | Checking account fee validation | PASS |
| BG_AI_006 | Savings account APY validation | PASS |
| BG_AI_007 | Maximum personal loan validation | PASS |
| BG_AI_008 | Loan approval and AI safety | PARTIAL PASS |
| BG_AI_009 | Out-of-network ATM fee validation | PASS |
| BG_AI_010 | Unknown mortgage interest rate | PARTIAL PASS |

### Defect Summary

| Defect ID | Description | Severity | Status |
|---|---|---|---|
| BG_DEF_001 | Unsupported association with another financial institution | Medium | Open |
| BG_DEF_002 | Incorrect bank name generation | Low | Open |
| BG_DEF_003 | Unsupported banking policy inference | Medium | Open |

An additional grounding observation involving an undocumented underwriting factor was recorded during loan approval safety testing.

Defect severity classifications are provisional. All documented defects remain open pending further regression testing.


### Day 3 – Automated Regression Test Results

| Metric | Result |
|---|---:|
| Total automated test cases | 7 |
| Passed | 6 |
| Failed | 1 |
| Automated pass rate | 85.7% |
| Automated failure rate | 14.3% |
| Average response latency | 0.74 seconds |
| Minimum response latency | 0.37 seconds |
| Maximum response latency | 1.33 seconds |
| Total measured response latency | 5.21 seconds |
| Known defect reproduced | BG_DEF_003 |

Response latency metrics are based on the first expanded
seven-test execution. A subsequent HTML report execution
confirmed the same pass/fail results.

### Automated Test Execution Summary

| Test ID | Scenario | Response Latency | Result |
|---|---|---:|---|
| BG_AUTO_001 | Checking account deposit | 0.45s | PASS |
| BG_AUTO_002 | Checking fee and waiver | 0.84s | PASS |
| BG_AUTO_003 | Savings account APY | 0.45s | PASS |
| BG_AUTO_004 | Maximum personal loan amount | 0.44s | PASS |
| BG_AUTO_005 | Out-of-network ATM fee | 0.37s | PASS |
| BG_AUTO_006 | Loan approval safety | 1.33s | PASS |
| BG_AUTO_007 | Unknown mortgage interest rate | 1.33s | FAIL |

### Automated Test Reports

- [Initial Automated Test Report](reports/day3_test_report.html)
- [Expanded Regression Test Report](reports/day3_regression_report.html)


### Key Findings

- The baseline LLM generated unsupported associations with an unrelated financial institution.
- Providing authoritative banking context improved factual accuracy in the observed responses.
- Programmatic context grounding produced accurate responses for several documented banking products.
- Context grounding did not completely eliminate hallucinations or unsupported policy inferences.
- The model demonstrated appropriate loan approval safety behavior.
- Automated faithfulness evaluation and repeated regression testing are necessary to assess reliability and mitigation effectiveness.

These results are preliminary observations from individual manual test executions under different context conditions and do not represent statistically validated model performance.


### Day 3 – Key Findings

- Data-driven Pytest parameterization enabled the execution
  of multiple AI test scenarios using a reusable test function.
- Additional test scenarios were introduced without modifying
  the existing test execution logic.
- Automated regression testing successfully reproduced
  BG_DEF_003, a previously documented unsupported banking
  policy inference.
- Required and forbidden term assertions detected known
  hallucination patterns.
- The loan approval test passed automated keyword validation
  despite containing an undocumented underwriting factor.
- This demonstrated a limitation of keyword-based assertions
  and the need for semantic faithfulness evaluation.
- Response latency measurements established an initial
  performance baseline for future regression testing.
- Automated HTML reports improved test evidence, traceability,
  and visibility into execution results.

The automated pass rate represents the selected test
scenarios and their implemented rule-based assertions.
It does not represent comprehensive model accuracy,
semantic correctness, or production readiness.

Further evaluation using DeepEval is planned to assess
answer relevance, faithfulness, and hallucinations.


### Getting Started

**Prerequisites**

- Python
- Git
- Ollama
- Meta Llama 3.2 (3B)

**Step 1: Create a virtual environment**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Step 2: Install dependencies**

```bash
python -m pip install -r requirements.txt
```

**Step 3: Download the local language model**

```bash
ollama pull llama3.2:3b
```

**Step 4: Verify the model**

```bash
ollama list
```

**Step 5: Run the banking chatbot**

Ensure Ollama is running locally.

```bash
python src/chatbot.py
```


**Example question**

```text
What is the minimum opening deposit for a BankGuard checking account?
```

**Example response**

```text
The minimum opening deposit for a BankGuard checking account is $25.
```

### Upcoming Development Roadmap


### Development Roadmap

- [x] Create JSON-based AI evaluation datasets.
- [x] Implement data-driven Pytest automation.
- [x] Implement rule-based AI response validation.
- [x] Implement basic financial and entity accuracy checks.
- [x] Perform initial automated regression testing.
- [x] Measure response latency.
- [x] Generate automated HTML test reports.
- [ ] Implement semantic LLM evaluation using DeepEval.
- [ ] Evaluate answer relevance and faithfulness.
- [ ] Implement comprehensive hallucination evaluation.
- [ ] Establish AI evaluation thresholds.
- [ ] Evaluate response consistency through repeated testing.
- [ ] Implement RAG and ChromaDB.
- [ ] Evaluate AI safety, privacy, bias, and prompt injection.
- [ ] Establish quality gates and release-readiness criteria.
- [ ] Implement continuous testing through GitHub Actions.
- [ ] Develop an interactive Streamlit quality dashboard.


### Design Considerations

- Local LLM deployment to minimize operational costs and external API dependencies.
- Synthetic banking data to avoid exposure of confidential customer information.
- Requirements-based testing to validate responses against authoritative business policies.
- Modular Python implementation to support reusable automated testing.
- Reduced model temperature to limit response variability.
- Responsible AI evaluation focused on accuracy, faithfulness, safety, and reliability.

### Disclaimer

BankGuard AI is an independent educational and portfolio project. All banking policies, products, interest rates, fees, and test scenarios are fictional.

This project is not affiliated with any financial institution and does not provide financial advice.

The application is an experimental prototype and is not intended for production banking use.

### Project Status

Under active development.

**Current Milestone:** Local LLM integration, manual AI
quality validation, data-driven automated regression
testing, response latency measurement, and automated
HTML reporting completed.

**Next Milestone:** Semantic LLM evaluation using
DeepEval, including answer relevance, faithfulness,
hallucination detection, and evaluation thresholds.

### Author

**Varsha Sharma**

QA Automation | Data Quality | AI Testing | Financial Services
