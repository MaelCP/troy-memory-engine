import os
import json
import subprocess
import tempfile
import pytest
from memory.troy_memory import TroyMemory


@pytest.fixture
def mem(tmp_path):
    db = str(tmp_path / "test.db")
    return TroyMemory(db_path=db)


def _result(url, scope="annoying"):
    return {
        "url": url,
        "text": "test text",
        "score": 100,
        "source": "reddit",
        "scope": scope,
        "scraped_at": "2026-05-19T10:00:00",
    }


def _analysis(title="ADHD tools", scope="annoying", status="pending"):
    return {
        "title": title,
        "scope": scope,
        "pain_score": 14,
        "skill_match": 100,
        "som_class": "Large",
        "status": status,
        "notes": "test note",
        "analysed_at": "2026-05-19T10:00:00",
    }


# --- seen_url + save_results + get_results ---

def test_seen_url_false_for_new_url(mem):
    assert mem.seen_url("https://reddit.com/abc") is False


def test_seen_url_true_after_save(mem):
    mem.save_results([_result("https://reddit.com/abc")])
    assert mem.seen_url("https://reddit.com/abc") is True


def test_save_results_returns_count_of_inserted(mem):
    count = mem.save_results([_result("https://a.com"), _result("https://b.com")])
    assert count == 2


def test_save_results_skips_duplicate_url(mem):
    mem.save_results([_result("https://a.com")])
    count = mem.save_results([_result("https://a.com")])
    assert count == 0


def test_get_results_filters_by_scope(mem):
    mem.save_results([_result("https://a.com", scope="saas"), _result("https://b.com", scope="annoying")])
    results = mem.get_results("saas")
    assert len(results) == 1
    assert results[0]["scope"] == "saas"


def test_get_results_returns_all_fields(mem):
    mem.save_results([_result("https://x.com", scope="saas")])
    r = mem.get_results("saas")[0]
    assert r["url"] == "https://x.com"
    assert r["source"] == "reddit"
    assert r["score"] == 100


# --- save_analysis + get_analyses + update_status ---

def test_save_analysis_returns_int_id(mem):
    id_ = mem.save_analysis(_analysis())
    assert isinstance(id_, int)
    assert id_ > 0


def test_get_analyses_returns_all_when_no_scope(mem):
    mem.save_analysis(_analysis("A", scope="saas"))
    mem.save_analysis(_analysis("B", scope="annoying"))
    assert len(mem.get_analyses()) == 2


def test_get_analyses_filters_by_scope(mem):
    mem.save_analysis(_analysis("A", scope="saas"))
    mem.save_analysis(_analysis("B", scope="annoying"))
    results = mem.get_analyses(scope="saas")
    assert len(results) == 1
    assert results[0]["scope"] == "saas"


def test_get_analyses_returns_all_fields(mem):
    mem.save_analysis(_analysis("ADHD tools", scope="annoying"))
    a = mem.get_analyses()[0]
    assert a["title"] == "ADHD tools"
    assert a["pain_score"] == 14
    assert a["skill_match"] == 100
    assert a["som_class"] == "Large"
    assert a["status"] == "pending"
    assert a["notes"] == "test note"


def test_update_status_changes_status(mem):
    id_ = mem.save_analysis(_analysis())
    mem.update_status(id_, "commit")
    a = mem.get_analyses()[0]
    assert a["status"] == "commit"


def test_update_status_fold(mem):
    id_ = mem.save_analysis(_analysis())
    mem.update_status(id_, "fold")
    a = mem.get_analyses()[0]
    assert a["status"] == "fold"


# --- auto-create DB + data dir ---

def test_db_created_automatically_if_missing(tmp_path):
    db = str(tmp_path / "subdir" / "new.db")
    m = TroyMemory(db_path=db)
    assert m.seen_url("https://x.com") is False
    assert os.path.exists(db)


# --- CLI tests ---

def test_cli_list_analyses_empty(tmp_path):
    db = str(tmp_path / "cli.db")
    result = subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--list-analyses", "--db", db],
        capture_output=True, text=True,
    )
    assert result.returncode == 0
    assert json.loads(result.stdout) == []


def test_cli_save_analysis_and_list(tmp_path):
    db = str(tmp_path / "cli.db")
    subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--save-analysis", "--title", "ADHD tools", "--scope", "annoying",
         "--pain-score", "14", "--skill-match", "100", "--som-class", "Large",
         "--status", "pending", "--notes", "test", "--db", db],
        capture_output=True, text=True, check=True,
    )
    result = subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--list-analyses", "--db", db],
        capture_output=True, text=True,
    )
    data = json.loads(result.stdout)
    assert len(data) == 1
    assert data[0]["title"] == "ADHD tools"
    assert data[0]["pain_score"] == 14


def test_cli_list_analyses_filtered_by_scope(tmp_path):
    db = str(tmp_path / "cli.db")
    for scope in ("annoying", "saas"):
        subprocess.run(
            ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
             "--save-analysis", "--title", f"Idea {scope}", "--scope", scope,
             "--pain-score", "10", "--skill-match", "80", "--som-class", "Mid",
             "--status", "pending", "--db", db],
            capture_output=True, text=True, check=True,
        )
    result = subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--list-analyses", "--scope", "saas", "--db", db],
        capture_output=True, text=True,
    )
    data = json.loads(result.stdout)
    assert len(data) == 1
    assert data[0]["scope"] == "saas"


def test_cli_update_status(tmp_path):
    db = str(tmp_path / "cli.db")
    subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--save-analysis", "--title", "X", "--scope", "saas",
         "--pain-score", "10", "--skill-match", "80", "--som-class", "Mid",
         "--status", "pending", "--db", db],
        capture_output=True, text=True, check=True,
    )
    analyses = json.loads(subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--list-analyses", "--db", db],
        capture_output=True, text=True,
    ).stdout)
    id_ = analyses[0]["id"]
    subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--update-status", "--id", str(id_), "--status", "fold", "--db", db],
        capture_output=True, text=True, check=True,
    )
    updated = json.loads(subprocess.run(
        ["python3", "/home/mchanpeng/mchanpeng/git/sl/memory/troy_memory.py",
         "--list-analyses", "--db", db],
        capture_output=True, text=True,
    ).stdout)
    assert updated[0]["status"] == "fold"
