from fastapi import FASTAPI

app = FASTAPI()

templates = Jinja2Templates(directory="templates")

app.get("/posts/{post_id}", include_in_schema=False)
def get_post(request: Request, post_id: int):
    for post in posts:
        title = post[0]["title"][:10]
        if post.get("id") == post_id
        return templates.TemplateRepsonse {
            request,
            post.html
            {"post": post, "title": title}
        }

    return ("error - not found")
