"""Stage 1: content-based book recommender (Goodbooks-10k).

Put books.csv, tags.csv and book_tags.csv in the same folder as this file.
Install:  pip install pandas scikit-learn
Run:      python recommender.py
"""
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel

books = pd.read_csv("books.csv")
tags = pd.read_csv("tags.csv")
book_tags = pd.read_csv("book_tags.csv")

# 1. Remove noisy "shelf" tags that say nothing about the book's content
noise = {"to-read", "currently-reading", "favorites", "favourites", "owned",
         "books-i-own", "default", "kindle", "ebook", "library", "audiobook",
         "wish-list", "my-books", "owned-books", "to-buy", "i-own"}
tags = tags[~tags["tag_name"].isin(noise)]

# 2. Keep each book's 10 most popular remaining tags
bt = book_tags.merge(tags, on="tag_id")
bt = bt.sort_values("count", ascending=False).groupby("goodreads_book_id").head(10)
tag_text = (bt.groupby("goodreads_book_id")["tag_name"]
              .apply(" ".join).rename("tags").reset_index())
books = books.merge(tag_text, on="goodreads_book_id", how="left")
books["tags"] = books["tags"].fillna("")

# 3. Turn authors into single tokens, e.g. "Stephen King" -> "StephenKing"
books["authors_tok"] = books["authors"].apply(
    lambda a: " ".join(x.strip().replace(" ", "") for x in a.split(",")))

# 4. Combine everything into one text "soup" per book
books["soup"] = books["tags"] + " " + books["authors_tok"]

# 5. TF-IDF vectors (token_pattern keeps tags like "science-fiction" whole)
tfidf = TfidfVectorizer(token_pattern=r"\S+", lowercase=True)
matrix = tfidf.fit_transform(books["soup"])


def recommend(title, n=5):
    matches = books[books["title"].str.contains(title, case=False, regex=False)]
    if matches.empty:
        return f"No book found matching '{title}'"
    idx = matches.index[0]
    print(f"Because you liked: {books.loc[idx, 'title']}\n")
    scores = linear_kernel(matrix[idx], matrix).ravel()  # cosine similarity
    top = scores.argsort()[::-1][1:n + 1]                # skip the book itself
    return books.loc[top, ["title", "authors", "average_rating"]]


if __name__ == "__main__":
    for book in ["Gone Girl", "The Girl on the Train"]:
        result = recommend(book)
        print(result.to_string() if not isinstance(result, str) else result)
        print()