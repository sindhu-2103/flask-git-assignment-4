# Assignment 4: GitHub, Branching, Flask, MongoDB, Reset and Rebase

## 1. Repository Creation, SSH Clone, Branch, Commit and Merge

### Commands

```bash
ssh-keygen -t ed25519 -C "your_email@example.com"
cat ~/.ssh/id_ed25519.pub
git clone git@github.com:YOUR_USERNAME/flask-git-assignment-4.git
cd flask-git-assignment-4
git checkout -b JyothiSindhuSSK
git add .
git commit -m "Add Flask project files"
git checkout main
git merge JyothiSindhuSSK
```

### Explanation

I created a new GitHub repository and cloned it to my local machine using SSH. I created a new branch named after my username, added the Flask project files, committed the changes, and merged the branch into the main branch.

Screenshot: `screenshots/01_clone_branch_merge.png`

---

## 2. Updating JSON File in a New Branch

### Commands

```bash
git checkout -b JyothiSindhuSSK_new
git add data/items.json
git commit -m "Update API JSON data"
git checkout main
git merge JyothiSindhuSSK_new
git push origin main
```

### Conflict Resolution Commands

```bash
git checkout --theirs data/items.json
git add data/items.json
git commit -m "Resolve JSON merge conflict"
git push origin main
```

### Explanation

I created a new branch named `JyothiSindhuSSK_new` and updated the JSON file used by the `/api` route. After committing the change, I merged the branch into main. If a conflict occurs, I accept the changes from the new branch using `git checkout --theirs`.

Screenshot: `screenshots/02_json_update_merge.png`

---

## 3. Creating `master_1` and `master_2` Branches

### Commands

```bash
git checkout main
git checkout -b master_1
git add templates/todo.html
git commit -m "Add to-do frontend page"

git checkout main
git checkout -b master_2
git add app.py
git commit -m "Add backend route for to-do item submission"

git checkout main
git merge master_1
git merge master_2
git push origin main
```

### Explanation

I created two branches from main. In `master_1`, I created the To-Do frontend page with Item Name and Item Description fields. In `master_2`, I created the `/submittodoitem` backend route to accept POST data and store it in MongoDB. Then I merged both branches into main.

Screenshot: `screenshots/03_master_branches.png`

---

## 4. Enhancing To-Do Form, Soft Reset and Rebase

### Commands

```bash
git checkout master_1
git add templates/todo.html
git commit -m "Add Item ID field"
git add templates/todo.html
git commit -m "Add Item UUID field"
git add templates/todo.html
git commit -m "Add Item Hash field"

git checkout main
git merge master_1
git log --oneline
git reset --soft <ITEM_ID_COMMIT_HASH>
git commit -m "Keep to-do form with Item ID field"
git rebase main master_1
```

### Explanation

In `master_1`, I added Item ID, Item UUID, and Item Hash as separate commits. After merging into main, I used `git reset --soft` to roll back main to the commit where only the Item ID field was added. A soft reset keeps changes staged, so I recommitted the required state. Finally, I rebased `master_1` with main using `git rebase main master_1` without squashing commits, so the individual commit history is preserved.

Screenshot: `screenshots/04_reset_rebase.png`

---

## Flask Routes Created

### `/api` Route

```python
@app.route("/api")
def api_data():
    with open("data/items.json", "r") as file:
        data = json.load(file)
    return jsonify(data)
```

### `/submittodoitem` Route

```python
@app.route("/submittodoitem", methods=["POST"])
def submit_todo_item():
    todo_item = {
        "itemId": request.form.get("itemId"),
        "itemName": request.form.get("itemName"),
        "itemDescription": request.form.get("itemDescription")
    }
    database = get_database()
    database[TODO_COLLECTION].insert_one(todo_item)
    return redirect(url_for("success"))
```

## Conclusion

In this assignment, I practiced GitHub repository creation, SSH cloning, branch creation, merging, conflict resolution, Git reset, recommitting, rebasing, and Flask feature development with MongoDB Atlas.
