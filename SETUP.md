# Setup in the Claude desktop app

1. Unzip this folder somewhere permanent, such as `Documents`.
2. In the Claude desktop app, open **Code**. Choose **Local**, then **Open folder…**, and pick `hydro-saves`. Leave **Worktree** off.
3. Set the permission mode to **Accept edits**.
4. Type `/first-setup` followed by your email.
5. Type `/first-setup access` to connect Wiley and Elsevier, so papers download by themselves.
6. Type `/weekend sample` to test on three papers. Nothing is published.
7. When you like the sample, type `/first-setup publish` to create the GitHub repository. It is public, and anyone can read the issues at https://rafywrp.github.io/weekend-reads/.

# Every week

1. Friday: open your LinkedIn saved posts and click **LI Backlog (all)**. GitHub sends a reminder at about 4:40 pm Eastern in winter, 5:40 pm in summer (`.github/workflows/friday.yml`).
2. In the app, start a new Code session in this folder and type `/weekend`.
3. GitHub notifies you at about 7:40 am Eastern on Saturday and Sunday, with a link. If the issue has not been built, the notice says so. Change the time in `.github/workflows/notify.yml` (it uses UTC).

**LI Backlog (all)** exports everything you have saved, so nothing is missed. **LI Weekly (40)** is quicker but only reaches the newest 40, so use it only when you have saved fewer than that since the last time.

Missed a week? Do the same thing. Unread posts wait in the queue.

# Email subscribers

Readers sign up through Buttondown, which keeps their addresses and handles unsubscribing. GitHub emails them each issue at about 7:50 am Eastern in winter, 8:50 in summer, on its own day. An issue finished later that day or the next goes out when it is published.

1. Create an account at https://buttondown.com and an API key in its settings.
2. On GitHub, open the repository's Settings, then Secrets and variables, then Actions. Add a secret named `BUTTONDOWN_API_KEY` and paste the key there, never in chat.
3. Put your Buttondown username in `config.json` under `buttondown` and rebuild the pages. The Subscribe button then appears.

Running **Email subscribers** by hand in the Actions tab makes a draft in Buttondown and sends nothing.

# If a paper still has no PDF

You can leave it: the entry uses the open full text or the abstract. To add it, drop the PDF in `papers/` under any filename and ask Claude to update the entry. PDFs are never uploaded to GitHub.

# Changing the name or look

Edit `config.json` for the title, your name and role, tagline and section names, and `scripts/style.css` for colors and type. Then ask Claude to rebuild the pages.
