# 패처 빌드 및 검사

## 구성

- `patcher/patcher.py`: Windows GUI와 파일 검증·패치 엔진
- `payload/manifest.json`: 지원 원본/완성 파일의 크기·SHA-256·CUE 정보
- `payload/sectors.bin.z`: 수정된 1,213개 2,352바이트 섹터의 압축 변경분
- `tools/build_exe.py`: PyInstaller 단일 EXE 빌드
- `tools/build_payload.py`: 로컬 원본과 한글판으로 변경분 재생성
- `tests/test_patcher.py`: 원본 디스크 식별자와 배포 데이터, 가상 파일을 이용한 보존·오류 처리 테스트

게임 원본 디스크와 완성 디스크는 저장소에 포함하지 않습니다.

## Windows EXE 빌드

Python 3.13 / PyInstaller 6.22.3으로 배포 파일을 만들었습니다.

```powershell
python -m pip install pyinstaller==6.22.3
python tools/build_exe.py
```

빌드한 패처는 다음 경로에 생성됩니다.

`dist/SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe`

빌드 환경에 따라 EXE 자체의 해시는 달라질 수 있습니다. 패치가 생성하는 CUE/BIN의 해시는 manifest와 일치해야 합니다.

## 검사

```powershell
python -m unittest discover -s tests -v
```

테스트 11개로 원본 디스크 식별자와 패치 데이터, 출력 바이트 일치, 기존 파일 보존, 잘못된 입력과 부족한 저장 공간에 대한 처리, 실패 시 임시 파일 정리를 검사합니다.

배포 EXE에서는 실제 일본판 원본으로 패치를 적용해 완성 Track 1/Track 2/CUE의 SHA-256 일치를 확인했습니다. 창 초기화와 이미 패치된 입력·기존 출력 폴더 거절도 별도로 확인했습니다. 스테이지 전체 플레이 검증을 뜻하지 않습니다.

## 명령행

GUI EXE이므로 명령행 결과는 `--report` JSON으로 받습니다.

```powershell
.\dist\SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe --info --report info.json
.\dist\SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe --check --source "original.cue" --report check.json
.\dist\SS-Mobile-Suit-Gundam-Kr-V1.1-R2-Patcher.exe --apply --source "original.cue" --output "new-output" --report result.json
```

성공은 종료 코드 0, 오류는 2입니다. 대상 파일을 먼저 검증한 뒤 새 임시 폴더에서 작성하고, 완성 해시까지 일치하면 최종 폴더명으로 바꿉니다. 원본을 수정하거나 기존 결과물 폴더를 덮어쓰지 않습니다.

## 변경분 형식

zlib 해제 후 `SSGKRP09`(8바이트, 변경분 형식 식별자), big-endian 구간 수(u32), 각 구간의 오프셋(u64)·길이(u32)·대체 데이터 순서입니다. 정렬·중복·파일 경계와 압축/해제 데이터 SHA-256을 검사합니다. 사용자가 보유한 원본 파일을 복사하고 해당 구간만 적용합니다.
