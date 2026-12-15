from flask import Flask, render_template, request
from sklearn.metrics.pairwise import linear_kernel
from recommender import books, matrix  # reuses the data and vectors from stage 1

app = Flask(__name__)


def get_recommendations(title, n=5):
    """Return (matched_title, list_of_result_dicts), or (None, []) if not found."""
    matches = books[books["title"].str.contains(title, case=False, regex=False)]
    if matches.empty:
        return None, []
    idx = matches.index[0]
    scores = linear_kernel(matrix[idx], matrix).ravel()
    top = scores.argsort()[::-1][1:n + 1]
    results = books.loc[top, ["title", "authors", "average_rating"]].to_dict("records")
    return books.loc[idx, "title"], results


@app.route("/", methods=["GET", "POST"])
def home():
    query, matched, results, error = "", None, [], None
    if request.method == "POST":
        query = request.form.get("title", "").strip()
        if query:
            matched, results = get_recommendations(query)
            if matched is None:
                error = f"No book found matching '{query}'. Try another title."
    return render_template("index.html", query=query, matched=matched,
                           results=results, error=error)


if __name__ == "__main__":
    app.run(debug=True)
