from python.git_standup import format_header

def test_format_header_zero_commits():
    assert format_header("dev-scripts", 0) == "dev-scripts: No commits found"
    
def test_format_header_one_commit():
    assert format_header("dev-scripts", 1) == "dev-scripts: 1 commit"

def test_format_header_multiple_commit():
     assert format_header("dev-scripts", 3) == "dev-scripts: 3 commits"
