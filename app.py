from flask import Flask, render_template
import os

app = Flask(__name__)


# ================= ROBOTS.TXT =================

@app.route("/robots.txt")
def robots():
    return """User-agent: *
Allow: /
Sitemap: https://python-course-qczt.vercel.app/sitemap.xml
""", 200, {"Content-Type": "text/plain"}


# ================= SITEMAP =================

@app.route("/sitemap.xml")
def sitemap():

    sitemap_xml = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">

    <url>
        <loc>https://python-course-qczt.vercel.app/</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/tools</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/about</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/contact</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/tool-details</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/prompts</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/word-counter</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/meta-tag-generator</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/background-remover</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/robofy-review-2026.html</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/how-to-write-better-ai-prompts-2026.html</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/top-10-free-ai-tools-2026.html</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/top-10-free-ai-image-generators.html</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/best-ai-automation-tools-small-businesses-2026.html</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/best-ai-meeting-assistants-2026.html</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-writing-tools-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-tools-for-small-businesses-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-tools-for-freelancers-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-tools-for-content-creators-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-tools-for-students</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-tools-for-teachers-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-tools-for-youtubers-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-coding-assistants-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-ai-resume-builders-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/best-free-ai-video-generators-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/chatgpt-beginner-guide</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/chatgpt-vs-gemini-2026</loc>
    </url>

    <url>
        <loc>https://python-course-qczt.vercel.app/blog/claude-vs-chatgpt-2026</loc>
    </url>

</urlset>"""

    return sitemap_xml, 200, {"Content-Type": "application/xml"}


# ================= GOOGLE VERIFICATION =================

@app.route("/google853ead28f29bf53f.html")
def google_verification():
    return "google-site-verification: google853ead28f29bf53f.html"


# ================= HOME =================

@app.route("/")
def home():
    return render_template("index.html")


# ================= TOOLS =================

@app.route("/tools")
def tools():
    return render_template("tools.html")

@app.route("/meta-tag-generator")
def meta_tag_generator():
    return render_template("meta-tag-generator.html")

# ================= BACKGROUND REMOVER =================

@app.route("/background-remover")
def background_remover():
    return render_template("background-remover.html")

# ================= ABOUT =================

@app.route("/about")
def about():
    return render_template("about.html")


# ================= TOOL DETAILS =================

@app.route("/tool-details")
def tool_details():
    return render_template("tool-details.html")


# ================= CONTACT =================

@app.route("/contact")
def contact():
    return render_template("contact.html")

# ================= BLOG =================

@app.route("/blog")
def blog():
    return render_template("blog.html")

@app.route("/blog/<article>")
def blog_article(article):
    return render_template(article + ".html")

# ================= AI PROMPTS =================

@app.route("/prompts")
def prompts():
    return render_template("prompts.html")

@app.route("/word-counter")
def word_counter():
    return render_template("word-counter.html")

# ================= ARTICLES =================

@app.route("/robofy-review-2026.html")
def robofy_review():
    return render_template("robofy-review-2026.html")


@app.route("/how-to-write-better-ai-prompts-2026.html")
def ai_prompts_article():
    return render_template("how-to-write-better-ai-prompts-2026.html")


@app.route("/top-10-free-ai-tools-2026.html")
def free_ai_tools_article():
    return render_template("top-10-free-ai-tools-2026.html")


@app.route("/top-10-free-ai-image-generators.html")
def ai_image_generators_article():
    return render_template("top-10-free-ai-image-generators.html")

@app.route("/best-ai-automation-tools-small-businesses-2026.html")
def ai_automation_small_business_article():
    return render_template("best-ai-automation-tools-small-businesses-2026.html")

@app.route("/best-ai-meeting-assistants-2026.html")
def ai_meeting_assistants_article():
    return render_template("best-ai-meeting-assistants-2026.html")

# ================= LEGAL PAGES =================

@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

@app.route("/terms")
def terms():
    return render_template("terms.html")

@app.route("/disclaimer")
def disclaimer():
    return render_template("disclaimer.html")

@app.route("/dmca")
def dmca():
    return render_template("dmca.html")

# ================= LOGIN / SIGNUP =================

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

# ================= TEST =================

@app.route("/test")
def test():
    return "Website is working!"


# ================= RUN =================

if __name__ == "__main__":

    port = int(os.environ.get("PORT", 8080))

    app.run(
        host="0.0.0.0",
        port=port,
        debug=False
    )