import contextlib
import importlib.util
import io
import pathlib
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1] / "skills/investor-relations-agent"
spec = importlib.util.spec_from_file_location("dilution", ROOT / "scripts/dilution.py")
di = importlib.util.module_from_spec(spec)
spec.loader.exec_module(di)
HEAD = "kind,name,amount,cap,discount,cap_type,rate,months\n"
# The company in Appendix II of Y Combinator's SAFE user guide, read 31 Dec 2026
GUIDE = HEAD + "shares,Founders,9250000,,,,,\noptions,Given,300000,,,,,\noptions,Promised,350000,,,,,\npool,Free,100000,,,,,\n{}safe,B,800000,8000000,,post,,\n"
A_POST, A_PRE = "safe,A,200000,4000000,,post,,\n", "safe,A,200000,3800000,,pre,,\n"


def rows(text):
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "c.csv")
        p.write_bytes(text if isinstance(text, bytes) else text.encode())
        return di.read(str(p))


def run(text, *more):
    with tempfile.TemporaryDirectory() as t:
        p = pathlib.Path(t, "c.csv")
        p.write_bytes(text if isinstance(text, bytes) else text.encode())
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            code = di.main([str(p), *(more or ("--raise", "1m", "--pre", "10m"))])
        return code, buf.getvalue()


def shares(r):
    return round(925000000 / r["total"], 1), round(100 * r["got"][0] / r["total"], 1), round(r["price"], 3)


def test_the_three_examples_of_the_guide():
    # founders 51.54, A 3.28, price 1.1144 | 55.32, 3.53, 0.6577 (B converts at the round price) | 51.40, 3.42, 1.1115 (A is an older pre-money SAFE)
    assert shares(di.round_at(rows(GUIDE.format(A_POST)), 15e6, 5e6, .10)) == (51.5, 3.3, 1.114)
    low = di.round_at(rows(GUIDE.format(A_POST)), 8.8e6, 2.2e6, .10)
    assert shares(low) == (55.3, 3.5, .658) and low["how"] == ["cap", "round price"]
    pre = di.round_at(rows(GUIDE.format(A_PRE)), 15e6, 5e6, .10)
    assert (round(9250000 / pre["total"], 3), round(pre["got"][0] / pre["total"], 3), round(pre["price"], 3)) == (.514, .034, 1.112)


def test_everything_adds_up_to_one():
    r = rows(GUIDE.format(A_POST))
    x = di.round_at(r, 9e6, 3e6, .12)
    assert abs(sum(i["amount"] for i in r if i["kind"] in ("shares", "options", "pool")) + sum(x["got"]) + x["extra"] + x["new"] - x["total"]) < 1
    assert abs(x["new"] / x["total"] - .25) < 1e-9 and abs((100000 + x["extra"]) / x["total"] - .12) < 1e-9


def test_note_with_interest_and_the_better_of_cap_and_discount():
    r = rows(HEAD + "shares,F,1000000,,,,,\nnote,N,100000,50000000,20%,pre,6,12\n")
    x = di.round_at(r, 5e6, 1e6, 0)
    assert r[1]["amount"] == 106000 and x["how"] == ["discount"] and abs(x["got"][0] * x["price"] - 106000 / .8) < 1


def test_numbers():
    assert di.number("1,234.50", "x") == 1234.5 and di.number("$1.5m", "x") == 1.5e6 and di.number("500000 EUR", "x") == 5e5 and di.number(" ", "x") is None
    for bad in ("about 5", "1.234.567", "5,00", "-3"):
        try:
            di.number(bad, "x")
        except di.Stop:
            continue
        raise AssertionError(bad)


def test_unclear_input_stops_the_run():
    ok = "shares,F,1000,,,,,\n"
    for text in ("", HEAD, "kind,name\nshares,F\n", HEAD + "safe,A,100,1000,,post,,\n", HEAD + ok + "safe,A,100,1000,,,,\n", HEAD + ok + "safe,A,100,,0.2,,,\n",
                 HEAD + ok + "loan,A,100,,,,,\n", HEAD + ok + "safe,A,,1000,,post,,\n", HEAD + ok + "safe,A,2000,1000,,post,,\n"):
        code, out = run(text)
        assert code == 2 and "NOTHING CALCULATED" in out, (text, out)
    assert run(HEAD + ok, "--raise", "1m", "--pre", "9,000,000")[0] == 2
    assert di.main(["/no/such.csv", "--raise", "1", "--pre", "1m"]) == 2


def test_one_row_quotes_semicolons_utf16():
    assert "Bo, " in run(HEAD + '"shares","Bo, ""Al""","1,000",,,,,\n')[1]
    code, out = run((HEAD + "shares,F,1000,,,,,\n").replace(",", ";").encode("utf-16"))
    assert code == 0 and "90.9%" in out


def test_warns_when_a_quarter_is_gone():
    code, out = run(HEAD + "shares,F,1000000,,,,,\nsafe,A,900000,3000000,,post,,\n")
    assert code == 1 and "WARNING" in out


def test_worked_example_shows_what_the_script_prints():
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        assert di.main([str(ROOT / "scripts/sample/captable.csv"), "--raise", "3m", "--pre", "6m,12m,18m", "--pool", "10"]) == 0
    assert buf.getvalue().strip() in (ROOT / "references/worked-example.md").read_text()


# Found in the script sweep of 2 January 2027. Each of these failed before v0.5.3.
def test_interest_is_never_left_out_without_a_word():
    ok = HEAD + "shares,F,1000000,,,,,\n"
    for tail in ("8,", ",18"):
        code, out = run(ok + f"note,N,100000,,20,,{tail}\n")
        assert code == 2 and "rate and months" in out, out
    assert run(ok + "note,N,100000,,20,,,\n")[0] == 0 and run(ok + "note,N,100000,,20,,8,18\n")[0] == 0 and run(ok + "note,N,100000,,20,,0,18\n")[0] == 0


def test_a_number_cut_at_its_commas_stops_the_run():
    for text in (HEAD + "shares,F,8,000,000\n", "kind,name,amount\nshares,F,8,000,000\n"):
        code, out = run(text)
        assert code == 2 and "quotes" in out, out
