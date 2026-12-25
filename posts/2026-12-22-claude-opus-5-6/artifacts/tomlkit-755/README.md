# tomlkit #755 재현 기록 (2026-12-25)

- 실행 주체: Claude(클라우드 컨테이너). 저자가 직접 실행한 시험이 아니다. 모델을 호출하지 않았고 모델 성능 시험도 아니다.
- 대상: 공개 저장소 python-poetry/tomlkit(MIT). 수정 커밋 `3cbff92ce475dbf130bfd15ca4bb5609fac9d70d`(2026-12-23), 수정 직전 커밋 `c923a4e08755c6fab3f81fe7c374e38b731ec7a3`.
- 환경: Python 3.13.18, pytest 9.2.0. PyPI 최신 배포판은 2026-12-25 확인 시점에 0.15.3.

## 명령

```bash
pip install tomlkit==0.15.3 pytest
python repro.py                                    # output-repro.txt
git clone https://github.com/python-poetry/tomlkit && cd tomlkit
git checkout c923a4e08755c6fab3f81fe7c374e38b731ec7a3   # 수정본은 3cbff92
PYTHONPATH=$PWD python -m pytest -q --ignore=tests/test_toml_tests.py tests
PYTHONPATH=$PWD python -m pytest -q <이 폴더>/check_values.py
```

## 입력과 평가 기준

- `repro.py`: 마지막 값이 다른 값과 같은 줄에 있고 뒤에 주석이 있는 배열에 `append(9000)`.
- 통과 기준: 고친 문서를 다시 읽었을 때 원래 값과 추가한 값이 모두 있고 주석 수가 그대로일 것. 줄바꿈 모양은 보지 않는다.
- `check_values.py`: 52개 조건. 입력 예시는 수정 커밋에 추가된 공개 테스트에서 가져왔고 기준은 Claude가 작성했다.

## 결과

| 코드 | 저장소 테스트 | 값 보존 검사 |
|---|---|---|
| 수정 직전 | 852개 통과 | 44개 실패, 8개 통과 |
| 수정 커밋 | 867개 통과(추가된 테스트 포함) | 52개 통과 |

## 한계

- `tests/test_toml_tests.py`는 별도 서브모듈 자료가 필요해 뺐다.
- 값 보존 검사는 버그가 알려진 뒤에 만들었다. 실패 비율 44/52는 버그의 빈도나 모델의 실패율을 뜻하지 않는다.
