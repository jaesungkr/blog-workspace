"""tomlkit #755 의미 검사. 줄바꿈·들여쓰기 모양은 채점하지 않고 값과 주석의 보존만 본다."""
import pytest
from tomlkit import api, parse

# 입력은 tomlkit #755에 추가된 공개 테스트에서 가져왔다(MIT).
DOCS = [
    "x = [\n    1, 2,  # one\n    3, 4,  # two\n]\n",
    "x = [\n    1, 2,  # one\n    3, 4  # two\n]\n",
    "x = [\n  1, 2,  # one\n  3, 4,  # two\n]\n",
    "x = [1, 2,  # one\n]\n",
    "x = [\r\n    1, 2,  # one\r\n]\r\n",
    "x = [\n  0,\n    1, 2,  # one\n]\n",
    "x = [\n\n    1, 2,  # one\n]\n",
    "x = [\n\t1, 2,  # one\n]\n",
    "x = [\n  1,2 # c\n]\n",
    "x = [\n      1 # one\n     ,2  # two\n    ]\n",
]
OPS = {
    "append": lambda a: (a.append(5), [5])[1],
    "extend": lambda a: (a.extend([5, 6]), [5, 6])[1],
    "insert_end": lambda a: (a.insert(len(a), 5), [5])[1],
    "append_twice": lambda a: (a.append(5), a.append(6), [5, 6])[2],
}

@pytest.mark.parametrize("op", OPS)
@pytest.mark.parametrize("src", DOCS)
def test_parsed(src, op):
    before = parse(src)["x"].unwrap()
    doc = parse(src)
    added = OPS[op](doc["x"])
    out = doc.as_string()
    assert parse(out)["x"].unwrap() == before + added
    assert doc["x"].unwrap() == before + added
    assert out.count("#") == src.count("#")

@pytest.mark.parametrize("kw,first", [
    (dict(comment="one"), (1, 2)),
    (dict(comment="one", newline=False), (1, 2)),
    (dict(comment="c", indent="", newline=False), (1,)),
])
@pytest.mark.parametrize("op", OPS)
def test_built(kw, first, op):
    a = api.array()
    a.add_line(*first, **kw)
    added = OPS[op](a)
    out = a.as_string()
    assert parse("x = " + out)["x"].unwrap() == list(first) + added
    assert "# " + kw["comment"] in out
