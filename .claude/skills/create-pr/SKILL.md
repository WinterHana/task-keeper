---
name: create-pr
description: 현재 브랜치의 커밋과 변경 사항을 분석해 GitHub Pull Request 제목과 본문을 작성하고, 승인 후 gh CLI로 PR를 생성한다. "PR 만들어줘", "풀리퀘스트 생성", "PR 올려줘" 요청에 사용한다.
allowed-tools: Bash(git branch *) Bash(git log *) Bash(git diff *) Bash(gh pr view *) Bash(gh pr status *)
---
# GitHub PR Creator Skill
## Current Branch
!`git branch --show-current`
## Commits against main
!`git log main..HEAD --oneline`
## Diff stat
!`git diff main..HEAD --stat`
## Goal
현재 브랜치의 변경 사항을 분석하여 구조화된 Pull Request를 생성한다.
## Instructions
1. 현재 브랜치가 `main`이면 새 작업 브랜치 생성을 제안한다.
2. 푸시되지 않은 커밋이 있으면 PR 생성 전에 push 필요 여부를 확인한다.
3. `resources/pr_template.md`를 읽고 PR 본문을 채운다.
4. 관련 Issue 번호가 있으면 `Closes #123` 또는 `Relates to #123`로 연결한다.
5. PR 제목과 본문을 사용자에게 보여주고 승인한다.
6. 승인 후 `gh pr create --title "<제목>" --body "<본문>" --base main`을 실행한다.
## Constraints
- PR 생성 전 저장소, base 브랜치, 현재 브랜치를 명확하게 보여준다.
- UI 변경이 있으면 PR 본문에 스크린샷 필요 항목을 남긴다.
- 사용자의 승인 없이 push나 PR 생성 명령을 실행하지 않는다.