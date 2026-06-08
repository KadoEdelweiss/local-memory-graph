from local_memory_graph.text import cosine_similarity, keyword_list, shared_keywords, term_vector


def test_keyword_list_ranks_repeated_terms():
    keywords = keyword_list("Graph notes graph memory privacy memory graph", limit=3)

    assert keywords == ["graph", "memory", "notes"]


def test_cosine_similarity_detects_related_texts():
    left = term_vector("local notes connect memory graph ideas")
    right = term_vector("memory graph links related notes")

    assert cosine_similarity(left, right) > 0.3


def test_shared_keywords_returns_overlap():
    overlap = shared_keywords("sqlite notes privacy", "privacy notes graph")

    assert overlap == ["notes", "privacy"]
