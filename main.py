from fastapi import FastAPI

app=FastAPI(
    title='Xử lý danh sách sách theo trạng thái',
    description='son'
)

course=[
    {
        "id": 1,
        "title": "Python Basic",
        "author": "Nguyen Van A",
        "category": "programming",
        "year": 2022,
        "is_available": True
    },
    {
        "id": 2,
        "title": "python Medium",
        "author": "Nguyen Van B",
        "category": "programming",
        "year": 2023,
        "is_available": False
    },
]

@app.get('/books/available')
def get_books_available():
    lst=[]
    for i in course:
        if i['is_available'] is True:
            lst.append(i)
    return lst

@app.get('/books/borrowed')
def get_books_borrow():
    lst=[]
    for i in course:
        if i['is_available'] is False:
            lst.append(i)
    return lst