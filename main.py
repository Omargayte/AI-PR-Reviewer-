import os
from github import Auth, Github
from google import genai

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
REPO_NAME = os.getenv("GITHUB_REPOSITORY", "Omargayte/AI-PR-Reviewer-")


def get_pr_diff(pr):
    files = pr.get_files()
    diff_parts = []
    for file in files:
        if file.patch:
            diff_parts.append(f"File: {file.filename}\n{file.patch}")
    return "\n\n".join(diff_parts)


def review_code_with_gemini(client, title, body, diff_text):
    prompt = (
        "أنت مهندس برمجيات خبير ومراجع أكواد (Senior Code Reviewer).\n"
        "راجع التعديلات البرمجية التالية في هذا الـ Pull Request وقدّم مراجعة واضحة ومختصرة باللغة العربية تتضمن:\n"
        "1. ملخص سريع للتغييرات.\n"
        "2. أي أخطاء برمجية أو ثغرات أمنية أو مشاكل محتملة في الأداء.\n"
        "3. اقتراحات عملية لتحسين جودة الكود (إن وجدت).\n\n"
        f"عنوان الـ PR: {title}\n"
        f"وصف الـ PR: {body or 'لا يوجد وصف'}\n\n"
        f"التغييرات البرمجية (Diff):\n{diff_text}\n"
    )
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return response.text


def main():
    print("Script started...")

    if not GITHUB_TOKEN or not GEMINI_API_KEY:
        print("Error: Missing GITHUB_TOKEN or GEMINI_API_KEY environment variables.")
        return

    auth = Auth.Token(GITHUB_TOKEN)
    g = Github(auth=auth)
    repo = g.get_repo(REPO_NAME)
    gemini_client = genai.Client(api_key=GEMINI_API_KEY)

    pulls = repo.get_pulls(state="open")

    if pulls.totalCount == 0:
        print("No open Pull Requests found.")
        return

    for pr in pulls:
        print(f"Reviewing PR #{pr.number}: {pr.title}")
        diff_text = get_pr_diff(pr)

        if not diff_text.strip():
            print(f"No code changes found in PR #{pr.number}, skipping.")
            continue

        review_comment = review_code_with_gemini(
            gemini_client, pr.title, pr.body, diff_text
        )
        pr.create_issue_comment(
            f"## 🤖 مراجعة الذكاء الاصطناعي (AI Code Review)\n\n{review_comment}"
        )
        print(f"Successfully posted review on PR #{pr.number}")


def calculate_discount(price, discount_percent):
    return price - (price * discount_percent / 100)


if __name__ == "__main__":
    main()
