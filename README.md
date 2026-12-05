<p align="center"><img src="docs/images/title.png" alt="기동전사 건담 한글 타이틀 화면" width="650"></p>

# 기동전사 건담 · 세가 새턴 한글 패치 V0.9

**Mobile Suit Gundam (Japan)** · Sega Saturn · **T-13303G V1.000**

일본판 『기동전사 건담』에 한글 UI와 별도 영상·보이스·내레이션 자막을 적용하는 Windows EXE 패처입니다.

**[V0.9 다운로드](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/tag/V0.9)** · [SHA-256 목록](SHA256SUMS.txt) · [원본·결과물 해시](HASHES.json)

## 적용 내용

- 타이틀·메뉴·스테이지 제목·지원/무장 화면과 대사 UI 등 **217개 이미지** 한글화
- 원작 대사 UI **132개**, 제작진 **207줄** 한글화
- 영상·보이스·내레이션 **67개 미디어 / 282개 자막 큐**
- “아무로, 갑니다!”를 포함한 영상 누락 대사 **19큐** 추가
- 영상 밖 내레이션 **14개 / 52큐**에 전용 자막 기능 적용
- 원본 영상·음성 재인코딩 없이 자막을 별도로 표시
- 두 줄 자막 간격 조정, 캐릭터와 UI 앞에 자막 표시
- 한글 제목 화면과 겹치는 스테이지 제목 훅 자막 **24개** 제외
- 반각 공백과 용도별 폰트 글리프 적용, 메뉴 중앙 정렬

V0.9은 현재 작업물을 묶은 공개판입니다. 전체 음성의 사람 청취 확정과 실기 검수가 완료된 버전은 아닙니다.

## 스크린샷

| 메뉴 | 대사 UI |
|---|---|
| <img src="docs/images/menu.png" alt="지원·무장 메뉴" width="390"> | <img src="docs/images/dialogue.png" alt="한글 대사 UI" width="390"> |

| 영상 자막 | 영상 밖 내레이션 자막 |
|---|---|
| <img src="docs/images/movie-subtitles.png" alt="아무로, 갑니다!" width="390"> | <img src="docs/images/narration-subtitles.png" alt="클리어 뒤 내레이션 자막" width="390"> |

| 전투 보이스 자막 | 제작진 |
|---|---|
| <img src="docs/images/battle-subtitles.png" alt="전투 중 보이스 자막" width="390"> | <img src="docs/images/credits.png" alt="한글 제작진" width="390"> |

## 패치 방법

1. [V0.9 릴리스](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/tag/V0.9)의 **SS-Mobile-Suit-Gundam-Kr-V0.9.zip**을 받아 압축을 풉니다.
2. **SS-Mobile-Suit-Gundam-Kr-V0.9-Patcher.exe**을 실행합니다. Python 설치는 필요하지 않습니다.
3. 일본판 원본 **CUE**를 선택합니다. 연결된 **Track 1/Track 2 BIN 두 파일**도 있어야 합니다. Track 1 BIN을 직접 선택할 수도 있습니다.
4. 새 결과물 폴더를 지정하고 **한글 패치 적용**을 누릅니다. 원본 해시 확인 → 새 파일 작성 → 패치 → 결과물 해시 확인 순서로 진행합니다.
5. 완료 후 생성된 **Gundam-KR.cue**를 엽니다. 같은 폴더의 BIN 두 개를 함께 사용합니다.

Windows 64비트용입니다. 지원 원본은 아래 해시의 **2트랙 BIN/CUE 덤프**입니다. CHD/ISO 직접 입력은 지원하지 않습니다. 결과물을 저장할 여유 공간은 **600MB 이상**을 권장합니다.

원본 파일은 보존합니다. 이미 존재하는 결과물 폴더에는 덮어쓰지 않습니다. 새 디스크로 완전히 재부팅하고, 이전 패치판의 에뮬레이터 세이브스테이트는 불러오지 마세요.

## SHA-256

### 지원하는 원본

| 파일 | 크기(바이트) | SHA-256 |
|---|---:|---|
| Track 1 BIN | 524,178,480 | `ae13a5c924c25f3483ae9b1a2a139b3e0985c0b4f0f9d059bf7024068cc79e33` |
| Track 2 BIN | 1,764,000 | `20b149d292750604557b1f1b6c55ef77d4e94694d63775d0f76032efc7c78695` |

원본 파일명은 변경되어 있어도 CUE의 연결 관계와 파일 내용이 맞으면 됩니다.

### 완성 파일

| 파일 | SHA-256 |
|---|---|
| Gundam-KR-Track01.bin | `507be4191611eba07a73c64c3a1a89bea4598127f1628e60e79b26c2763b74ab` |
| Gundam-KR-Track02.bin | `20b149d292750604557b1f1b6c55ef77d4e94694d63775d0f76032efc7c78695` |
| Gundam-KR.cue | `27c162440ddbca59b2ac79d3e243173efd14539d34988f9b60582aa5da97907d` |

Track 2 오디오는 원본과 같습니다. 패치가 끝나면 결과물 폴더의 **patch-result.json**에도 검증 결과가 기록됩니다.

### 배포 파일

| 파일 | SHA-256 |
|---|---|
| SS-Mobile-Suit-Gundam-Kr-V0.9-Patcher.exe | `336d05dc94633048c84c8df7b253958f06704ab8f7b9c97c7ee15adae6d5be10` |
| SS-Mobile-Suit-Gundam-Kr-V0.9.zip | `1cc210df79f36e3147b7ecb8dda03b75f445c1d1ba688b69550841a043d83ca8` |

## 폰트·라이선스

Galmuri, Neo둥근모, Noto Sans KR 및 Noto Sans KR 파생 글꼴을 사용했습니다. [라이선스와 고지](THIRD_PARTY_NOTICES.md)를 참조하세요. 패처 소스는 MIT License입니다. 게임과 원작 이미지·음성의 권리는 각 권리자에게 있습니다.

## 개발·오류 제보

[패처 빌드 및 검사 방법](docs/DEVELOPMENT.md) · [이슈 등록](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/issues)

오류 제보에는 적용한 원본의 SHA-256, 발생 장면, 사용 중인 실행 환경을 함께 적어 주세요.
