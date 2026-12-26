from riffedit.importers.ascii_tab import parse_rows


def test_bare_blocks_do_not_fuse_frets():
    assert parse_rows("--1\n---\n\n2--\n---", 2) == ["--1-2--", "-------"]


def test_mute_rows_keep_string_identity():
    assert parse_rows("XX\nx\n0-", 3) == ["XX", "x-", "0-"]


def test_existing_separator_needs_no_extra_column():
    assert parse_rows("1-\n--\n2-\n--", 2) == ["1-2-", "----"]
