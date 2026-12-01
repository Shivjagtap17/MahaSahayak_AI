# Git branching and deployment environments

## 1. Keep one codebase; separate branches and runtime environments

Do not create duplicate folders such as `development/`, `testing/`, and `production/` containing copies of the application. Keep one codebase and promote the same reviewed changes through environments.

## 2. Branch model

| Branch | Purpose | Target environment |
|---|---|---|
| `feature/<ticket>-<short-name>` | A short-lived change | No shared deployment; CI only |
| `develop` | Integration of completed features | Development |
| `staging` | Release candidate and QA/UAT | Testing / staging |
| `main` | Approved, releasable code | Production |
| `hotfix/<ticket>-<short-name>` | Urgent production correction, branched from `main` | Tested, then production |

## 3. Promotion path

1. Create a feature branch from `develop`.
2. Commit the change and push the feature branch.
3. Open a pull request from the feature branch into `develop`.
4. CI must pass before merging. The merged `develop` branch is the development candidate.
5. Open a pull request from `develop` into `staging`. After integration, regression and user-acceptance tests pass, merge it.
6. Open a pull request from `staging` into `main`. Review the release candidate and merge only when approved.
7. Create a version tag such as `v0.1.0` on the production commit.
8. For a hotfix, branch from `main`, test it, merge into `main`, and then bring the same fix back into `staging` and `develop`.

Avoid direct commits to `staging` and `main`. Do not use force-push on shared branches.

## 4. GitHub Actions environments

Create these deployment environments in GitHub repository Settings > Environments when the plan and repository visibility support them:

- `development`
- `testing`
- `production`

The intended mapping is:

- `develop` -> `development`
- `staging` -> `testing`
- `main` -> `production`

Later, the deployment workflow will reference the matching GitHub environment. Configure production with the strongest available protections and approval. Keep AWS deployment disabled until the AWS resources and costs are explicitly approved.

## 5. Runtime configuration and secrets

Use the same application code in all environments, with different runtime configuration:

- Development: local database and synthetic/test data.
- Testing: separate test database and test storage; never copy real applicant documents into it.
- Production: separate production resources, restricted access, backups, monitoring and approved data-retention rules.

Commit only `.env.example` with placeholder names. Never commit `.env`, passwords, API keys, tokens, private documents or AWS credentials. Store production runtime secrets in AWS Secrets Manager when AWS is introduced. Prefer GitHub-to-AWS OIDC short-lived role access for deployment rather than long-lived AWS access keys.

## 6. CI versus CD

- Continuous Integration (CI): automatically install dependencies and run tests on pushes and pull requests. This starter includes `.github/workflows/ci.yml`.
- Continuous Delivery/Deployment (CD): after CI passes, deploy a selected branch or release to its target environment. CD is intentionally not configured yet because no AWS resources or costs have been approved.

## 7. Local commands

Create the branches after the GitHub remote named `origin` has been configured and the first commit is available:

```powershell
git switch main
git switch -c develop
git push -u origin develop

git switch -c staging
git push -u origin staging

git switch develop
```

Start a feature:

```powershell
git switch develop
git pull origin develop
git switch -c feature/MAHA-001-scheme-catalogue
```

After making changes:

```powershell
git add .
git commit -m "feat: add initial scheme catalogue"
git push -u origin feature/MAHA-001-scheme-catalogue
```

Then open a pull request on GitHub into `develop`.

## 8. Day-one CI validation

Install test dependencies locally and run the same tests as GitHub Actions:

```powershell
pip install -r requirements-dev.txt
python -m pytest -q
```

The workflow currently tests the FastAPI home and health endpoints. Add new tests as features are implemented.
