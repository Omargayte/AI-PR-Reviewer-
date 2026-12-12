# 🤖 AI PR Reviewer

An automated GitHub Pull Request code review agent powered by **Python**, **GitHub Actions**, and **Large Language Models (LLMs)**.

## 🚀 Overview
This tool automatically triggers whenever a new Pull Request is opened or updated. It fetches the code diffs via the GitHub API, analyzes the changes for logic bugs, security vulnerabilities, and code quality issues, and posts structured inline/summary review feedback directly on the PR.

## 🛠️ Tech Stack
* **Language:** Python 3 (`PyGithub`, `requests` / LLM SDK)
* **CI/CD & Automation:** GitHub Actions (`.github/workflows/review.yaml`)
* **AI Integration:** LLM API for automated static analysis and code reasoning

## ⚙️ How It Works
1. **Trigger:** A Pull Request event triggers the GitHub Actions workflow.
2. **Diff Extraction:** `main.py` authenticates via `GITHUB_TOKEN` and retrieves the modified files and patches.
3. **AI Evaluation:** The code changes are evaluated against software engineering best practices.
4. **Automated Feedback:** The agent posts a clear, actionable review comment back to the Pull Request.
