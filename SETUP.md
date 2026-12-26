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

Missed a week? Do the same thing. Unread posts wait in the queue.

# If a paper still has no PDF

You can leave it: the entry uses the open full text or the abstract. To add it, drop the PDF in `papers/` under any filename and ask Claude to update the entry. PDFs are never uploaded to GitHub.

# Changing the name or look

Edit `config.json` for the title, your name and role, tagline and section names, and `scripts/style.css` for colors and type. Then ask Claude to rebuild the pages.
