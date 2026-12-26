---
name: first-setup
description: One-time setup of Weekend Reads - Hydrology, AI, and Science on this computer, and creating its GitHub repository
disable-model-invocation: true
argument-hint: "[your email | access | publish]"
---

Arguments given: $ARGUMENTS

Rafy uses the Claude desktop app, so run every command for him and explain results in plain words. When something needs his own hands, give one instruction at a time.

## With an email address

1. Find Python 3.10 or later: try `python --version`, then `python3 --version`, then `py --version`. On Windows it may exist only inside Anaconda or Miniconda; look in the usual install folders. If there is none, ask him to install it from python.org with "Add python.exe to PATH" ticked, then quit and reopen the app. If the command is not plain `python`, add a line to `CLAUDE.md` under Layout: `Python command: ...`, and use it everywhere.
2. `python -m pip install -r requirements.txt`
3. `python scripts/setup.py --email EMAIL`. If the Downloads folder is wrong, ask him for the right one and pass `--downloads`.
4. Report whether Crossref and Unpaywall answered OK, and how many posts are known (587 at the start).
5. Check `git --version` and `gh --version`. If either is missing, give the link (git-scm.com/downloads, cli.github.com) and say it is needed only for publishing.

Finish by telling him to type `/weekend sample`. Do not create a repository yet.

## With `access`

Helps papers download by themselves. Take one publisher at a time.

1. Run `python scripts/setup.py` so `config.local.json` has the `wiley_token` and `elsevier_key` fields.
2. **Wiley (includes AGU journals):** he signs in at https://onlinelibrary.wiley.com/library-info/resources/text-and-datamining, reads the terms and requests a token. **Elsevier:** he creates a key at https://dev.elsevier.com. He agrees to the terms himself.
3. He opens `config.local.json` in the Files pane, pastes each key between the quotes and saves. Do not open that file.
4. `python scripts/paper.py access`. HTTP 401 usually means a wrong key. HTTP 403 usually means the publisher does not recognize the network: try again on campus or on Lehigh's VPN, group Library/International. "First page only" means Elsevier accepted the key but does not see full access for this connection. Give Rafy the status line it prints, to send to a Lehigh librarian.

## With `publish`

1. `gh auth status`. If he is not signed in, ask him to open the app's Terminal pane, run `gh auth login`, choose GitHub.com and sign in through the browser. Wait for him. Never ask for a token or password in chat.
2. If this folder is not a git repository: `git init -b main`.
3. `git add -A`, then `git status`. Stop if anything from `data/private/`, `papers/` (other than `.gitkeep`) or `config.local.json` is staged.
4. If git has no name or email set, ask him what to use, and set them for this repository only.
5. Commit as `Set up Weekend Reads - Hydrology, AI, and Science`.
6. Ask him to confirm the name (`repo` in `config.json`) and whether it should be public or private. Then `gh repo create weekend-reads --public --source=. --push` (or `--private`). If public, turn on GitHub Pages from `main`, folder `/`. The current repository is public, with the site at https://rafywrp.github.io/weekend-reads/.
7. Give him the repository link.
8. If the push is refused because of the `workflow` scope, ask him to run `gh auth refresh -h github.com -s workflow` in the Terminal pane, then push again.
9. Send a test notice: `gh workflow run notify.yml`, wait for it with `gh run watch`, and confirm an issue titled `Test notice` or `Ready to read` was opened. Ask him whether the email or phone notification arrived. If not, send him to https://github.com/settings/notifications to turn on Email and On GitHub for participating and @mentions, and to allow notifications in the GitHub mobile app.
