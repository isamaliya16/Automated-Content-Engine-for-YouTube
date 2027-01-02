from ui import output

def test_rows():
    r = output.rows("00:00 | Intro | Hello\n- [01:10] - [01:40] | Clip | Why")
    assert [x[0] for x in r] == ["00:00", "01:10"] and r[1][1] == "01:40"
    assert output.seconds("1:00:05") == 3605
