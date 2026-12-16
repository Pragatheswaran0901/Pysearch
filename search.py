def search_documents(query, index):

    words = query.lower().split()

    if not words:
        return []

    results = set(index.get(words[0], []))

    for word in words[1:]:
        results = results.intersection(index.get(word, []))

    return list(results)
def search_engine(query, index, documents):

    # Step 1: Find matching documents
    results = search_documents(query, index)

    # Step 2: Calculate relevance scores
    scores = rank_documents(query, documents)

    # Step 3: Sort matching documents by score
    ranked_results = sorted(
        results,
        key=lambda filename: scores.get(filename, 0),
        reverse=True
    )

    return ranked_results
def rank_documents(query, documents):

    scores = {}

    words = query.lower().split()

    for document in documents:

        content = document["content"].lower()

        score = 0

        for word in words:
            score += content.count(word)

        scores[document["filename"]] = score

    return scores