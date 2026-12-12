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
راجع التعديلات البرمجية التالية في هذا الـ Pull Request وقدّم مراجعة واضحة ومختصرة باللغة العربية تتضمن:
1. ملخص سريع للتغييرات.
2. أي أخطاء برمجية أو ثغرات أمنية أو مشاكل محتملة في الأداء.
3. اقتراحات عملية لتحسين جودة الكود (إن وجدت).

عنوان الـ PR: {title}
وصف الـ PR: {body or "لا يوجد وصف"}

التغييرات البرمجية (Diff):
```diff
{diff_text}
