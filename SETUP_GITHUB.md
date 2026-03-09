# GitHub Setup Checklist

## 1. Create and push repository
```bash
cd /Users/bayawchik/Project/cloud-troubleshooting-runbooks
git init
git checkout -b main
git add .
git commit -m "Initial scaffold: cloud troubleshooting runbooks and labs"
gh repo create cloud-troubleshooting-runbooks --public --source . --remote origin --push
```

## 2. Enable Discussions
- GitHub web UI -> repository -> Settings -> General -> Features -> enable Discussions.

## 3. Sync labels taxonomy
```bash
./scripts/sync_labels.sh <owner/repo>
```

## 4. Verify workflows
- Open Actions tab and confirm `CI` and `Label Sync` workflows are available.

## 5. Protect main branch
- Require pull request reviews.
- Require status checks: `validate`, `links`.
