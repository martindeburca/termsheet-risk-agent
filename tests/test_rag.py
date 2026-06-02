from termsheet_agent.rag import load_chunks


def test_knowledge_base_chunks():
    chunks = load_chunks()
    assert chunks, "knowledge base produced no chunks"
    # Every chunk carries its source file and a heading, and has non-trivial text.
    for c in chunks:
        assert c.source.endswith(".md")
        assert c.heading
        assert len(c.text) > 20

    sources = {c.source for c in chunks}
    assert "local_vol.md" in sources
    assert "lgm_hull_white.md" in sources


def test_chunks_split_on_headings():
    headings = {c.heading for c in load_chunks()}
    # Section headings from the notes should appear as distinct chunks.
    assert any("Risks not in model" in h for h in headings)
