from check_data import check_data


def test_check_data_finds_duplicate_record_and_bad_values(tmp_path):
    csv_path = tmp_path / "bad.csv"
    csv_path.write_text(
        "name,email,age,country,role\n"
        "Ada,ada@example.test,25,Example,Tester\n"
        "Ada,ada@example.test,25,Example,Tester\n"
        "Bo,broken-email,121,Example,Engineer\n",
        encoding="utf-8",
    )

    issues = check_data(csv_path)

    assert any("Мөр 3: бүрэн мөр давхардсан" in issue for issue in issues)
    assert any("Мөр 3: email=ada@example.test давхардсан" in issue for issue in issues)
    assert any("Мөр 4: email=broken-email" in issue for issue in issues)
    assert any("Мөр 4: age=121" in issue for issue in issues)


def test_check_data_accepts_clean_rows(tmp_path):
    csv_path = tmp_path / "clean.csv"
    csv_path.write_text(
        "name,email,age,country,role\n"
        "Ada,ada@example.test,25,Example,Tester\n",
        encoding="utf-8",
    )

    assert check_data(csv_path) == []
