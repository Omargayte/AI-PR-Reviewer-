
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
    prompt = f"""

    أنت مهندس برمجيات خبير ومراجع أكواد (Senior Code Reviewer).
    قم بمراجعة التغييرات البرمجية (Pull Request) التالية بدقة واحترافية باللغة العربية (مع إبقاء المصطلحات البرمجية بالإنجليزية).
    
    عنوان الـ PR: {pr_title}
    وصف الـ PR: {pr_body or "لا يوجد وصف"}
    
    التغييرات البرمجية (Code Diff):
    {diff_text}
    
    المطلوب في المراجعة:
    1. ملخص سريع لما يفعله هذا التعديل.
    2. اكتشاف أي أخطاء برمجية (Bugs) أو ثغرات أمنية محتملة.
    3. اقتراحات لتحسين جودة الكود والأداء (Best Practices).
    4. إذا كان الكود ممتازاً، اذكر ذلك باختصار.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )
    return response.text


def main():
    print("🚀 Script started...")

    if not GITHUB_TOKEN or not GEMINI_API_KEY:
        print(
            "❌ Error: Missing GITHUB_TOKEN or GEMINI_API_KEY environment variables."
        )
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
        print(f"🔍 Reviewing PR #{pr.number}: {pr.title}")
        diff_text = get_pr_diff(pr)

        if not diff_text.strip():
            print(f"⚠️ No code changes found in PR #{pr.number}, skipping.")
            continue

        review_comment = review_code_with_gemini(
            gemini_client, pr.title, pr.body, diff_text
        )
        pr.create_issue_comment(
            f"## 🤖 مراجعة الذكاء الاصطناعي (AI Code Review)\n\n{review_comment}"
        )
        print(f"✅ Successfully posted review on PR #{pr.number}")


if __name__ == "__main__":
    
أنت مهندس برمجيات خبير ومراجع أكواد (Senior Code Reviewer).
راجع التعديلات البرمجية التالية في هذا الـ Pull Request وقدّم مراجعة واضحة ومختصرة باللغة العربية تتضمن:
1. ملخص سريع للتغييرات.
2. أي أخطاء برمجية أو ثغرات أمنية أو مشاكل محتملة في الأداء.
3. اقتراحات عملية لتحسين جودة الكود (إن وجدت).

عنوان الـ PR: {title}
وصف الـ PR: {body or "لا يوجد وصف"}

التغييرات البرمجية (Diff):
```diff
{diff_text}

