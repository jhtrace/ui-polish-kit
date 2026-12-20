# UI Polish Kit

[English](README.md) · [스킬 본문](skills/ui-polish-kit/SKILL.md) · [동작 예제](skills/ui-polish-kit/assets/navigation.html) · [MIT 라이선스](LICENSE)

기존 앱이나 웹에서 불편한 한 가지를 찾아 고치고, 바뀐 동작을 확인하는 Codex·Claude Code 공용 스킬입니다. 팀의 글꼴과 색상, 공통 컴포넌트를 먼저 확인합니다. 화면을 보고 의견만 요청하면 파일은 그대로 둡니다.

<p>
  <img src="docs/light.png" width="260" alt="밝은 화면에서 전체 목록을 선택한 예제">
  <img src="docs/dark.png" width="260" alt="어두운 화면에서 저장한 항목만 보는 예제">
</p>

예제 HTML을 브라우저로 열어 필터를 빠르게 바꾸거나 저장 목록의 마지막 북마크를 해제해 보세요. **Solid bar**를 누르면 스크롤할 때의 반투명 효과를 끌 수 있습니다. 예제 데이터는 새로고침하면 초기화됩니다.

## 설치

[소스 ZIP](https://github.com/jhtrace/ui-polish-kit/archive/refs/heads/main.zip)을 풀고 `skills/ui-polish-kit` 폴더를 아래 위치에 통째로 복사하세요. 별도 설치 프로그램 없이 쓸 수 있습니다.

| 사용 도구 | 프로젝트 안에 둘 위치 | 새 대화에서 호출 |
|---|---|---|
| Codex | `.agents/skills/ui-polish-kit/` | `$ui-polish-kit` |
| Claude Code | `.claude/skills/ui-polish-kit/` | `/ui-polish-kit` |

모든 프로젝트에서 두 도구로 쓰려면 Git과 Python 3.10 이상으로 한 번에 설치하세요.

```sh
git clone https://github.com/jhtrace/ui-polish-kit.git
cd ui-polish-kit
python3 install.py --user
```

ZIP을 받았다면 `install.py`가 있는 위치에서 마지막 명령만 실행하세요. 특정 프로젝트에만 설치하려면 마지막 명령을 `python3 install.py --project /path/to/project`로 바꾸고 실제 경로를 입력하세요. 한 도구만 쓸 때는 끝에 `--client codex` 또는 `--client claude`를 붙입니다. 같은 이름의 폴더가 있으면 중단합니다. 업데이트할 때는 수정한 내용이 있는지 확인하고 기존 폴더를 백업하세요.

## 이렇게 요청하세요

- **검토만** — `$ui-polish-kit 이 화면에서 잘못 누르기 쉬운 곳 세 군데를 찾아줘. 코드는 건드리지 마.`
- **부분 수정** — `/ui-polish-kit 지금 디자인을 유지하고 글자와 여백만 맞춰줘. 작은 화면과 글자 확대도 확인해줘.`
- **아이폰 느낌** — `$ui-polish-kit 하단 탭을 구조, 손가락 반응, 유리 효과 순서로 다듬어줘. 동작 줄이기와 불투명 모드도 직접 확인해줘.`
- **앱과 웹 비교** — `$ui-polish-kit 사진 등록을 편집 화면으로 합쳐줘. 취소, 저장, 예전 링크, 원래 목록으로 돌아가기까지 비교해줘.`
- **전수 점검** — `$ui-polish-kit 로그인부터 설정까지 경로를 표로 정리하고, 같은 원인의 문제는 한 번에 고쳐줘. 검증한 범위와 남은 항목을 알려줘.`

## 가져가는 기준

- 기본 여백은 8·16·24, 아이콘처럼 촘촘한 부분은 4 단위로 봅니다. 본문 16/24, 작은 보조 글자 12/16, 터치 영역 48×48을 출발점으로 두고 플랫폼과 기존 기준에 맞춥니다.
- [사용 흐름](skills/ui-polish-kit/references/flows.md)에서는 중복 화면, 선택창, 입력 오류, 검색 위치, 권한, 사진 취소, 삭제 복원을 다룹니다. 결제와 대시보드는 그 기능을 다룰 때만 적용합니다.
- [아이폰 관련 세 가지](skills/ui-polish-kit/references/apple.md)는 한 화면에 순서대로 적용합니다. Peilin Wu의 화면 구성 스킬과 Emil Kowalski의 움직임 스킬은 내부 이름이 모두 `apple-design`이므로 출처를 구분합니다. `liquid-glass-js`는 웹용 라이브러리입니다. 이 이름으로 여러 구현이 있어 예시는 dashersw 저장소를 기준으로 삼았습니다.
- 기본 스킬과 예제는 별도 라이브러리나 API 키 없이 작동합니다. 외부 스킬 원본과 WebGL 코드는 포함하지 않습니다. 예제는 CSS로 반투명 배경과 불투명 대안을 구현합니다.
- [검증 가이드](skills/ui-polish-kit/references/verification.md)에 Playwright 웹 측정 도구와 Flutter 위젯 테스트 사용법이 있습니다. 실제 기기에서 확인해야 하는 부분을 구분합니다. 출처와 실행 명령은 [영문 안내](README.md)에 있습니다.
