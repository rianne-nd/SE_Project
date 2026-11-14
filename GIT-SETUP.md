# Git setup, one time

**Repository:** https://github.com/rianne-nd/SE_Project, **private**.

The first commit exists locally. **The push has not happened yet**, because this machine has no Git credential helper configured and the push needs your GitHub sign-in.

---

## Do this once

### 1. Create a personal access token

GitHub, **Settings**, **Developer settings**, **Personal access tokens**, **Tokens (classic)**, **Generate new token (classic)**.

- Scope: **repo**
- Expiry: 30 or 90 days, your choice
- Copy the token. It starts with `ghp_` and is shown only once.

### 2. Tell Git to remember it

```powershell
git config --local credential.helper store
```

This saves the token in plain text in your user folder. Acceptable for a private student repo on your own machine. If you prefer not to store it, skip this and Git will ask each push.

### 3. Push

```powershell
cd "C:\Users\Kath Puno\Downloads\SE"
git push -u origin main
```

When it asks:

| Prompt | What to enter |
|---|---|
| Username | your GitHub username, `rianne-nd` |
| Password | **the token**, not your GitHub password |

---

## After that

Every change:

```powershell
cd "C:\Users\Kath Puno\Downloads\SE"
git add -A
git commit -m "what changed and why"
git push
```

If `git add -A` errors with `unable to stat 'CON'`, ignore it. That is a Windows console device name, not a real file. It is already listed in `.gitignore`. If it still complains, run `git add -A -- . ':!CON'`.

---

## What is tracked

| Included | Excluded |
|---|---|
| All documents, diagrams, generators, and the SRS tooling | `_old-superseded/`, kept on disk but out of history |
| The interview records and surveys | `__pycache__` folders |
| The delivered presentation and the fishbone images | OS files such as `Thumbs.db` |
| The course PDFs and lesson slides | |

**Size:** about 37 MB, 159 files in the first commit. GitHub handles that comfortably.

---

## One warning

**The repository is private on purpose.** The client's real business name appears in the interview transcript, the delivered presentation, and the fishbone images. Every other document uses Client A.

Before making the repository public, scrub those three. The transcript is the hard one, because the client says the name himself.

---

## If the push fails

| Message | Meaning | Fix |
|---|---|---|
| `could not read Username` | No credentials and prompts disabled | Run the push yourself in a normal terminal |
| `Authentication failed` | Password used instead of token | Use the token |
| `remote: Repository not found` | Wrong account or not created | Confirm the repo exists and your account owns it |
| `src refspec main does not match any` | Branch is still `master` | `git branch -M main` |
| `unable to stat 'CON'` | Windows device name | Already ignored. Use the `':!CON'` exclusion |
