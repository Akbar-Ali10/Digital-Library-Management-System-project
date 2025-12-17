import streamlit as st
from library import Library

# Initialize library
if 'library' not in st.session_state:
    st.session_state.library = Library()
    # Add some sample data
    st.session_state.library.add_book("Python Crash Course", "Eric Matthes", "1", 5)
    st.session_state.library.add_book("Clean Code", "Robert C. Martin", "2", 3)
    st.session_state.library.add_user("Alice", "U1")
    st.session_state.library.add_user("Bob", "U2")

library = st.session_state.library

st.title("Digital Library Management System")

menu = st.sidebar.selectbox("Menu", ["Add Book", "Search by Title", "Search by Author", "Borrow Book", "Return Book", "View All Books", "Check Availability", "Add User"])

if menu == "Add Book":
    st.header("Add New Book")
    title = st.text_input("Title")
    author = st.text_input("Author")
    book_id = st.text_input("Book ID")
    copies = st.number_input("Total Copies", min_value=1, value=1)
    if st.button("Add Book"):
        library.add_book(title, author, book_id, copies)
        st.success("Book added successfully!") 

elif menu == "Search by Title":
    st.header("Search Book by Title")
    title = st.text_input("Enter Title")
    if st.button("Search"):
        results = library.search_by_title(title)
        if results:
            for book in results:
                st.write(str(book))
        else:
            st.write("No books found.")

elif menu == "Search by Author":
    st.header("Search Book by Author")
    author = st.text_input("Enter Author")
    if st.button("Search"):
        results = library.search_by_author(author)
        if results:
            for book in results:
                st.write(str(book))
        else:
            st.write("No books found.")

elif menu == "Borrow Book":
    st.header("Borrow Book")
    user_id = st.text_input("User ID")
    book_id = st.text_input("Book ID")
    if st.button("Borrow"):
        if library.borrow_book(user_id, book_id):
            st.success("Book borrowed successfully!")
        else:
            st.error("Borrow failed. Check user/book ID or availability.")

elif menu == "Return Book":
    st.header("Return Book")
    user_id = st.text_input("User ID")
    book_id = st.text_input("Book ID")
    if st.button("Return"):
        if library.return_book(user_id, book_id):
            st.success("Book returned successfully!")
        else:
            st.error("Return failed. Check user/book ID.")

elif menu == "View All Books":
    st.header("All Books")
    books = library.view_all_books()
    for book in books:
        st.write(str(book))

elif menu == "Check Availability":
    st.header("Check Book Availability")
    book_id = st.text_input("Book ID")
    if st.button("Check"):
        avail = library.check_availability(book_id)
        st.write(f"Available copies: {avail}")

elif menu == "Add User":
    st.header("Add New User")
    name = st.text_input("Name")
    user_id = st.text_input("User ID")
    if st.button("Add User"):
        library.add_user(name, user_id)
        st.success("User added successfully!")