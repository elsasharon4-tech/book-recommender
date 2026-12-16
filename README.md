# book-recommender
Book Recommender

A small web app that suggests books similar to one you already liked. Type a title, and it returns 5 recommendations. Built with Python, Flask, pandas and scikit-learn as a beginner-friendly introduction to recommender systems.

Live demo: add your PythonAnywhere link here after hosting

Features
Search by book title (partial matches work, e.g. "gone girl")
Returns 5 similar books with author and average rating
Friendly message when a book is not found
Content-based recommendations using book tags and authors
How it works

The recommender is content-based: it compares what books are about, not what other readers did.

Profile card for each book. For every book, I combine its 10 most popular reader tags (for example dystopian, young-adult) with its author name into one block of text. Noisy shelf tags such as to-read and favorites are removed first.
Text to numbers (TF-IDF). Each profile card is converted into a vector of numbers. TF-IDF gives rare, meaningful words (like dystopian) more weight than very common ones.
Similarity (cosine similarity). Two books are compared by the angle between their vectors, giving a score from 0 (nothing in common) to 1 (almost identical).
Recommend. For the chosen book, all 10,000 books are scored, sorted, and the top 5 (excluding the book itself) are shown.
title typed -> find book -> score against all books -> sort -> top 5 -> show on page
Evaluation

I tested the recommender manually with books I know well.

Input	Result	Verdict
The Girl on the Train	5 psychological thrillers by 5 different authors, including Gone Girl	Worked well
Gone Girl	3 other Gillian Flynn books plus 2 similar thrillers by other authors	Good, the author's other books are a natural next read
The Hunger Games	Other books in the same series plus the Uglies trilogy	Mixed: 3 of 5 results came from the same series
The Silent Patient	Not found	Book is newer than the dataset
Known limitations
Series and author bias. Because the author is part of the profile, books by the same author or in the same series tend to dominate the results.
Cold-start problem. The dataset dates from around 2017, so newer books cannot be found or recommended.
Tags only. The dataset has no book descriptions, so recommendations rely on tags and authors rather than the actual story.
Asymmetric results. Book A can recommend book B without B recommending A, because other books may rank higher for B.
Tech stack
Python
Flask (web framework and Jinja templates)
pandas (data handling)
scikit-learn (TF-IDF and cosine similarity)
HTML and CSS
Run it locally
Clone the repository and open the folder.
Install the requirements:
pip install flask pandas scikit-learn
Make sure books.csv, tags.csv and book_tags.csv are in the project folder.
Start the app:
python app.py
Open http://127.0.0.1:5000 in your browser.

To test the recommender alone in the terminal, run python recommender.py.

Project structure
book-recommender/
  app.py              Flask app (routes and page logic)
  recommender.py      Data loading, TF-IDF and recommend() function
  templates/
    index.html        Search page and results
  books.csv, tags.csv, book_tags.csv   Dataset files
Roadmap
[x] Stage 1: content-based recommender
[x] Stage 2: Flask web interface
[ ] Stage 3: collaborative filtering using reader ratings
[ ] Stage 4: hybrid recommender, "want to read" list, limit results per author
Dataset

Uses the Goodbooks-10k dataset by Zygmunt Zając, which contains about 10,000 popular books and their reader tags and ratings. Please see the dataset's repository for its license and terms.
# LIVE-DEMO
LINK:https://book-recommender-0dfi.onrender.com
"Hosted on a free plan, so the first load may take about a minute."


What I learned
How text can be turned into vectors and compared with cosine similarity
Why recommender systems face cold-start and bias problems
How to connect a data science function to a Flask web app
How to structure, document and publish a project on GitHub