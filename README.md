<p align="center"><img src="docs/images/title.png" alt="기동전사 건담 한글 타이틀 화면" width="650"></p>

# 기동전사 건담 · 비공식 한글화 정식 버전 V1.1

세가 새턴 일본판 **Mobile Suit Gundam (Japan)** · **T-13303G V1.000**

한글화 **기타 깎는 노인**

**[V1.1 R2 패처 받기](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/download/V1.1/SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe) · [사용법 포함 ZIP](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/download/V1.1/SS-Mobile-Suit-Gundam-Kr-V1.1-R2.zip)**

R2는 타이틀 메뉴의 글자를 창 가운데에 맞춘 수정본입니다. 이어하기가 있을 때와 없을 때의 가로·세로 정렬을 모두 조정했습니다. 기존 V1.1 파일도 보존했습니다. 새로 받으실 때는 파일명에 **R2**가 있는 파일을 선택하세요.

[전체 릴리스](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/tag/V1.1) · [R2 해시](SHA256SUMS.txt) · [첫 배포판 안내](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/tree/V1.1)

## V1.1에서 달라진 점

- 타이틀 로고의 한글 비율과 은빛 입체감을 다듬고 대사 15곳과 자막 66곳을 교정했습니다.
- 전투 중 START를 누르면 다시하기, 저장하기, 나가기, 타이틀 화면으로 이동하는 메뉴가 열립니다.
- 다시하기를 선택하면 **스테이지 진입 당시의 WB**를 복원합니다. 전투 중에 늘거나 줄어든 WB는 다음 시도에 반영되지 않습니다.
- 엔딩에서 ‘주식회사 반다이’ 아래에 ‘한글화’와 ‘기타 깎는 노인’을 두 줄로 중앙 정렬했습니다.

## 패치 방법

1. [ZIP](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/download/V1.1/SS-Mobile-Suit-Gundam-Kr-V1.1-R2.zip)을 받아 압축을 풀고 `SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe`를 실행합니다. [EXE만 받기](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/releases/download/V1.1/SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe)도 가능합니다.
2. **일본판 원본 CUE**를 선택합니다. CUE에 연결된 Track 1과 Track 2 BIN 파일이 모두 필요합니다.
3. 새 결과물 폴더를 지정하고 **한글 패치 적용**을 누릅니다. 패처가 원본과 완성 파일의 SHA-256을 확인합니다.
4. 완성된 BIN 두 개를 같은 폴더에 두고 **Gundam-KR.cue**로 새로 부팅합니다.

기존 패치판을 사용했다면 일본판 원본에 V1.1 R2를 새로 적용하세요. 이전 버전에서 만든 에뮬레이터 세이브스테이트는 불러오지 마세요.

Windows 64비트에서 실행되며 Python을 따로 설치할 필요가 없습니다. 여유 공간은 600MB 이상을 권장합니다. Track 1 BIN도 직접 선택할 수 있습니다. CHD와 ISO는 직접 입력할 수 없습니다. 원본은 보존하며 기존 결과물 폴더에는 덮어쓰지 않습니다.

## 전투 중 일시정지

<p align="center"><img src="docs/images/pause.png" alt="전투 중 일시정지 메뉴" width="520"></p>

**START**로 열고 위아래로 이동합니다. **A, C, START**로 결정하고 **B**로 취소합니다. 나가기는 즉시 동작합니다. 다른 세 항목은 확인창에서 ‘아니오’가 먼저 선택됩니다.

| 메뉴 | 동작 |
|---|---|
| 다시하기 | 현재 스테이지의 처음으로 돌아갑니다. 후반부에서 눌러도 처음 진입했을 때의 WB를 복원합니다. |
| 저장하기 | 전투 중에도 본체 백업 RAM의 **기존 이어하기 기록을 덮어씁니다**. 저장한 스테이지의 처음부터 이어할 수 있습니다. |
| 나가기 | 일시정지를 풀고 전투를 계속합니다. |
| 타이틀 화면으로 | 자동 저장 없이 타이틀로 돌아갑니다. |

WB 복원은 **다시하기**에 적용됩니다. 저장하기는 스테이지 시작점을 기록하며 전투 중 위치, 체력, WB 잔액을 저장하지 않습니다.

## 한글화 범위

타이틀, 메뉴, 스테이지 제목, 지원·무장 화면, 대사창 132개와 엔딩 크레딧 209줄을 포함해 이미지 217개를 한글화했습니다. 메뉴는 중앙 정렬하고 용도별 글꼴과 반각 공백을 사용했습니다.

영상과 음성 67개에 자막 282개를 별도로 표시합니다. 이 중 52개는 영상 밖 내레이션 14개에 대응합니다. 원본 영상 30개와 음성 195개를 재인코딩하지 않았습니다. 캐릭터 앞에 자막이 보이도록 하고 두 줄 자막의 간격을 조정했습니다. 한글 스테이지 제목과 겹치는 낭독 자막은 생략했습니다.

## 게임 화면

| 이어하기가 있을 때 | 이어하기가 없을 때 |
|---|---|
| <img src="docs/images/title.png" alt="세 항목 메뉴" width="390"> | <img src="docs/images/title-two.png" alt="두 항목 메뉴" width="390"> |

| 작전 지도 | 대사창 |
|---|---|
| <img src="docs/images/menu.png" alt="작전 지도" width="390"> | <img src="docs/images/dialogue.png" alt="대사창" width="390"> |

| 영상 자막 | 영상 밖 내레이션 |
|---|---|
| <img src="docs/images/movie-subtitles.png" alt="영상 자막" width="390"> | <img src="docs/images/narration-subtitles.png" alt="영상 밖 내레이션" width="390"> |

| 전투 보이스 | 저장 확인 |
|---|---|
| <img src="docs/images/battle-subtitles.png" alt="전투 보이스" width="390"> | <img src="docs/images/confirm-save.png" alt="저장 확인" width="390"> |

| 다시하기 확인 | 다시 시작한 전투 |
|---|---|
| <img src="docs/images/confirm-restart.png" alt="다시하기 확인" width="390"> | <img src="docs/images/retry.png" alt="다시 시작한 전투" width="390"> |

<p align="center"><img src="docs/images/credits.png" alt="엔딩 크레딧의 제작 및 한글화 표기" width="660"></p>

## SHA-256

### 지원하는 원본

| 파일 | 크기(바이트) | SHA-256 |
|---|---:|---|
| Track 1 BIN | 524,178,480 | `ae13a5c924c25f3483ae9b1a2a139b3e0985c0b4f0f9d059bf7024068cc79e33` |
| Track 2 BIN | 1,764,000 | `20b149d292750604557b1f1b6c55ef77d4e94694d63775d0f76032efc7c78695` |

### 완성 파일

| 파일 | SHA-256 |
|---|---|
| `Gundam-KR-Track01.bin` | `528d36f70d1866a7ec7061e7fd7ea41aba36bbc7a609a9e53c44a0c3a7891735` |
| `Gundam-KR-Track02.bin` | `20b149d292750604557b1f1b6c55ef77d4e94694d63775d0f76032efc7c78695` |
| `Gundam-KR.cue` | `27c162440ddbca59b2ac79d3e243173efd14539d34988f9b60582aa5da97907d` |

Track 2는 원본과 같습니다. 패치 폴더의 `patch-result.json`에도 결과가 기록됩니다.

### 배포 파일

| 파일 | SHA-256 |
|---|---|
| `SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe` | `1359ce395a58f9eec745216bce16e7789e303cecb63e87550019aa6be144894a` |
| `SS-Mobile-Suit-Gundam-Kr-V1.1-R2.zip` | `200b1631309b7db7fd251cad644a7a827127e1f737e6003369a86c2cc43263c4` |

[전체 해시와 파일 정보](HASHES.json) · [SHA256SUMS.txt](SHA256SUMS.txt)

## 검증과 문의

R2는 타이틀 메뉴 좌표만 변경했습니다. 두 가지 메뉴에서 모든 항목을 선택해 글자 위치와 색을 확인했습니다. 엔딩과 WB 복원 동작은 V1.1에서 확인했으며, R2에서는 관련 데이터가 동일한지 대조했습니다.

일본판 원본에 배포 EXE를 적용해 완성 파일 세 개의 해시를 대조했습니다. Beetle Saturn에서 엔딩과 일시정지 동작을 확인했습니다. WB 복원 시험에는 별도 세이브와 시험용 WB 값을 사용했습니다. 전 스테이지 플레이, 모든 음성의 재청취, 새턴 실기 검증은 진행하지 않았습니다.

[검증 결과](docs/validation.json) · [패처 빌드와 테스트](docs/DEVELOPMENT.md) · [오류 제보](https://github.com/OldManCraveGuitars-bit/SS-Mobile-Suit-Gundam-Kr/issues)

오류를 제보할 때는 발생 장면, 실행 환경, 패치 버전과 원본 해시를 알려 주세요.

## 권리와 라이선스

사용자가 보유한 일본판 원본이 필요합니다. 배포 파일에는 게임 디스크가 포함되어 있지 않습니다. 게임과 원작 이미지·음성의 권리는 각 권리자에게 있습니다. 패처 소스에는 MIT 라이선스를 적용합니다. 갈무리, Neo둥근모, Noto Sans KR 및 파생 글꼴 관련 정보는 [라이선스와 고지](THIRD_PARTY_NOTICES.md)에서 확인할 수 있습니다.
