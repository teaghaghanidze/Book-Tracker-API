from flask import Flask, jsonify, request
import json
import os
app3 = Flask(__name__)

@app3.route("/")
def home_page():
    return jsonify([
                    {"greet": "კეთილი იყოს შენი ფეხი ვებ-ბიბლიოთეკაში!"},
                    {"წიგნების სია": "/books"},
                    {"წიგნის დეტალური ინფორმაცია": "/book/"},
                    {"წიგნების ძებნა ჟანრით": "/book_genres/"},
                    {"წიგნების ძებნა ავტორით": "/book_authors/"},
                    {"წიგნის ფლეილისთი": "/playlist/"},
                    {"წიგნის ფლეილისთის დამატება": "/add_playlist/"},
                    {"წიგნის ფლეილისთის წაშლა": "/delete_playlist/"},
                    {"წიგნის დამატება": "/add_book"},
                    {"წიგნის რედაქტირება": "/edit/"},
                    {"წიგნის წაშლა": "/delete/"},
                    {"ფავორიტი წიგნების სია": "/favourites"},
                    {"წიგნის ფავორიტებში დამატება": "/add_to_fav"},
                    {"წიგნის ფავორიტებიდან წაშლა": "/delete_fav/"}
                    ])

data_file = "library.json"
def load_books():
    if not os.path.exists(data_file):
        return[]
    with open(data_file, "r", encoding="utf-8") as library:
        return json.load(library)

@app3.route("/books")
def all_books():
    books = load_books()
    fav_books = load_favourites()
    all_book = []
    favorite_ids = [fav["id"] for fav in fav_books]
    for book in books:
        book_info = {
            "id": book["id"],
            "title": book["title"],
            "author": book["author"],
            "release in": book["release in"],
            "genre": book["genre"],
            "rate": book["rate"],
            "status": book["status"],
            "playlist": len(book["playlist"]),
            "is favourite": book["id"] in favorite_ids
        }
        all_book.append(book_info)
    return jsonify(all_book)

@app3.route("/book/<int:book_id>")
def book_details(book_id):
    books = load_books()
    fav_books = load_favourites()
    favorite_ids = [fav["id"] for fav in fav_books]
    for book in books:
        if book["id"] == book_id:
            details = {
            "title": book["title"],
            "author": book["author"],
            "release in": book["release in"],
            "genre": book["genre"],
            "rate": book["rate"],
            "status": book["status"],
            "playlist": len(book["playlist"]),
            "id": book["id"],
            "is favourite": book["id"] in favorite_ids
            }
            return jsonify(details)
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა :( "}), 404

@app3.route("/book_genres/<book_genre>")
def book_genres(book_genre):
    books = load_books()
    fav_books = load_favourites()
    favorite_ids = [fav["id"] for fav in fav_books]
    genre = []
    found_genre = False
    for book in books:
        if book["genre"] == book_genre:
            details2 = {
                "title": book["title"],
                "author": book["author"],
                "release in": book["release in"],
                "genre": book["genre"],
                "rate": book["rate"],
                "status": book["status"],
                "playlist": len(book["playlist"]),
                "id": book["id"],
                "is favourite": book["id"] in favorite_ids
            }
            genre.append(details2)
            found_genre = True
    if found_genre:
        return jsonify(genre)
    return jsonify({"error": "მითითებული ჟანრით წიგნი ვერ მოიძებნა! :( "}), 404

@app3.route("/book_authors/<book_author>")
def book_authors(book_author):
    books = load_books()
    fav_books = load_favourites()
    favorite_ids = [fav["id"] for fav in fav_books]
    authors = []
    found_author = False
    for book in books:
        if book["author"] == book_author:
            details3 = {
                "title": book["title"],
                "author": book["author"],
                "release in": book["release in"],
                "genre": book["genre"],
                "rate": book["rate"],
                "status": book["status"],
                "playlist": len(book["playlist"]),
                "id": book["id"],
                "is favourite": book["id"] in favorite_ids
            }
            authors.append(details3)
            found_author = True
    if found_author:
        return jsonify(authors)
    return jsonify({"error": "მითითებული ავტორით წიგნი ვერ მოიძებნა! :( "}), 404

def save_book(new_book):
    with open(data_file, "w", encoding="utf-8") as library:
        json.dump(new_book, library, ensure_ascii=False, indent=4)

@app3.route("/add_book", methods=['POST'])
def add_book():
    data = request.get_json()
    books = load_books()
    new_book = {
        "title": data.get("title"),
        "author": data.get("author"),
        "release in": data.get("release in"),
        "genre": data.get("genre"),
        "rate": data.get("rate"),
        "status": data.get("status"),
        "playlist": [],
        "id": len(books)+1
    }
    books.append(new_book)
    save_book(books)
    return jsonify(new_book,{"message": "თქვენი წიგნი დაემატა წიგნების სიას! :) "}), 200

@app3.route("/playlist/<int:book_id>")
def playlist(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            playlist_data = {
            "id": book["id"],
             "title": book["title"],
             "playlist": book["playlist"]
            }
            return jsonify(playlist_data)
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა! :( "}), 404

@app3.route("/add_playlist/<int:book_id>", methods=['POST'])
def add_playlist(book_id):
    books = load_books()
    data = request.get_json()
    new_playlist = data.get("playlist")
    for book in books:
        if book["id"] == book_id:
            for song in new_playlist:
                book["playlist"].append(song)
            save_book(books)
            return jsonify({"message": "თქვენი ფლეილისთი დაემატა წიგნს! :) "}), 200
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა! :( "}), 404

@app3.route("/delete_playlist/<int:book_id>", methods=['DELETE'])
def delete_playlist(book_id):
    books = load_books()
    for book in books:
        if book["id"] == book_id:
            book["playlist"] = []
            save_book(books)
            return jsonify({"message": "თქვენი ფლეილისთი წაიშალა წიგნიდან! :) "}), 200
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა! :( "}), 404

@app3.route("/edit/<int:book_id>", methods=['PUT'])
def edit_book(book_id):
    books = load_books()
    data = request.json
    found_id = False
    for book in books:
        if book["id"] == book_id:
            book["rate"] = data["rate"]
            book["status"] = data["status"]
            book["playlist"] = data["playlist"]
            found_id = True
            break
    if found_id:
        save_book(books)
        return jsonify({"message": "თქვენი წიგნი რედაქტირდა! :) "}), 200
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა :( "}), 404

@app3.route("/delete/<int:book_id>", methods=['DELETE'])
def delete_book(book_id):
    books = load_books()
    found = False
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            found = True
            break
    if found:
        save_book(books)
        return jsonify({"message": "თქვენი წიგნი წაიშალა! :) "}), 200
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა :( "}), 404

data_file2 = "favourites.json"
def load_favourites():
    if not os.path.exists(data_file2):
        return []
    with open(data_file2, "r", encoding="utf-8") as fav:
        return json.load(fav)

def save_to_fav(new_book):
    with open(data_file2, "w", encoding="utf-8") as fav:
        json.dump(new_book, fav, ensure_ascii=False, indent=4)

@app3.route("/favourites")
def favourites():
    fav_books = load_favourites()
    books = load_books()
    all_book = []
    for fav in fav_books:
        playlist1 = [len(book["playlist"]) for book in books if book["id"] == fav["id"]]
        book_info = {
            "id": fav["id"],
            "title": fav["title"],
            "author": fav["author"],
            "release in": fav["release in"],
            "genre": fav["genre"],
            "rate": fav["rate"],
            "status": fav["status"],
            "playlist": playlist1
        }
        all_book.append(book_info)
    return jsonify(all_book)

@app3.route("/add_to_fav", methods=['POST'])
def add_to_fav():
    fav_books = load_favourites()
    books = load_books()
    data = request.get_json()
    book_id = data.get("id")
    for book in books:
        if book["id"] == book_id:
            for fav in fav_books:
                if fav["id"] == book_id:
                    return jsonify({"message": "ეს წიგნი უკვე ფავორიტებშია!"}), 400
            fav_books.append(book)
            save_to_fav(fav_books)
            return jsonify({"message": "თქვენი წიგნი დაემატა ფავორიტებს! :) "}), 200
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა :( "}), 404

@app3.route("/delete_fav/<int:book_id>", methods=['DELETE'])
def delete_from_fav(book_id):
    fav_books = load_favourites()
    for fav in fav_books:
        if fav["id"] == book_id:
            fav_books.remove(fav)
            save_to_fav(fav_books)
            return jsonify({"message": "თქვენი წიგნი წაიშალა ფავორიტებიდან! :) "}), 200
    return jsonify({"error": "მითითებული ID-ით წიგნი ვერ მოიძებნა :( "}), 404

app3.run(debug=True)