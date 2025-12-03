import pytest
from main import BooksCollector

class TestBooksCollector:

    @pytest.fixture(scope='function')
    def collector(self):
        collector = BooksCollector()
        return collector

#1
    @pytest.mark.parametrize('name', [
        'Я',
        'Абвгде ёжзийклмно прстуфхцчшщъыьэюяа бвгд', #40 символов 
        'Бвгде ёжзийклмно прстуфхцчшщъыьэюяа бвгд', #39 символов
        '1984',
        'Pride and prejudice',
    ])    
    def test_add_new_book_valid_names(self, collector, name):
        collector.add_new_book(name)
        assert name in collector.books_genre
        assert collector.books_genre[name] == ''

    @pytest.mark.parametrize('name', [
        '',
        'Абвгде ёжзийклмно прстуфхцчшщъыьэюяа бвгде', #41 символ
        'Абвгде ёжзийклмно прстуфхцчшщъыьэюяа бвгдеё', #42 символа,
        'Слишком много символов ну очень много так нельзя совсем вообще',
    ])
    def test_add_new_book_invalid_names(self, collector, name):
        collector.add_new_book(name)
        assert len(collector.books_genre) == 0 and name not in collector.books_genre

    def test_add_new_book_already_in_list(self, collector):
        name = 'Эпоха невинности'
        collector.add_new_book(name)
        collector.add_new_book(name)
        assert collector.books_genre == {name: ''}

#2
    @pytest.mark.parametrize('name, genre', [
        ('Дюна', 'Фантастика'),
        ('Кладбище домашних животных', 'Ужасы'),
        ('Ночная тьма', 'Детективы'),
        ('Золотой телёнок', 'Комедии'),
        ('Путешествие Алисы', 'Мультфильмы'),
    ])
    def test_set_book_genre_valid_book_and_genre(self, collector, name, genre):
        collector.books_genre[name] = ''  
        collector.set_book_genre(name, genre)
        assert collector.books_genre[name] == genre

    def test_set_book_genre_invalid_genre(self, collector):
        collector.books_genre['Властелин колец'] = ''
        collector.set_book_genre('Властелин колец', 'Фэнтези')  
        assert collector.books_genre['Властелин колец'] == ''

#3 
    def test_get_book_genre_book_without_genre(self, collector):
        collector.books_genre['Метро 2033'] = ''
        assert collector.get_book_genre('Метро 2033') == ''

    def test_get_book_genre_book_with_genre(self, collector):
        collector.books_genre['Дюна'] = 'Фантастика'
        assert collector.get_book_genre('Дюна') == 'Фантастика'    

#4 
    def test_get_books_with_specific_genre_one_book(self, collector):
        collector.books_genre = {'Дюна': 'Фантастика'}
        result = collector.get_books_with_specific_genre('Фантастика')
        assert result == ['Дюна']

    @pytest.mark.parametrize('genre, name', [
        ('Фантастика', 'Дюна'),
        ('Детективы', 'Ночная тьма'),
        ('Мультфильмы', 'Путешествие Алисы'),
        ('Комедии', 'Ревизор'),
        ('Ужасы', 'Сияние'),  
        ])
    def test_get_books_with_specific_genre_valid_genres(self, collector, genre, name):
        collector.books_genre = {name: genre}
        result = collector.get_books_with_specific_genre(genre)
        assert sorted(result) == sorted([name])

    def test_get_books_with_specific_genre_multiple_books_of_one_genre(self, collector):
        collector.books_genre = {
        'Дюна': 'Фантастика',
        'Кладбище домашних животных': 'Ужасы',
        'Трудно быть богом': 'Фантастика',
        'Ночная тьма': 'Детективы'
        }
        result = collector.get_books_with_specific_genre('Фантастика')
        assert set(result) == {'Дюна', 'Трудно быть богом'} and len(result) == 2

#5
    def test_get_books_genre_empty(self, collector):
        result = collector.get_books_genre()
        assert result == {} 

    def test_get_books_genre_one_book(self, collector):
        collector.books_genre = {'Дюна': 'Фантастика'}
        result = collector.get_books_genre()
        assert result == {'Дюна': 'Фантастика'} 

    def test_get_books_genre_multiple_books(self, collector):
        collector.books_genre = {
        'Двенадцать стульев': 'Комедии',
        'Дюна': 'Фантастика',
        'Властелин колец': '',
        'Ночная тьма': 'Детективы',
        }
        result = collector.get_books_genre()
        expected = {
        'Двенадцать стульев': 'Комедии',
        'Дюна': 'Фантастика',
        'Властелин колец': '',
        'Ночная тьма': 'Детективы',
        }
        assert result == expected and len(result) == 4

#6
    def test_get_books_for_children_books_without_genre(self, collector):
        collector.books_genre = {
            'Метро 2033': '',
            'Белые ночи': '',
            'Дракула': ''
        }
        assert collector.get_books_for_children() == [] 

    def test_get_books_for_children_mixed_genres(self, collector):
        collector.books_genre = {
            'Дюна': 'Фантастика',
            'Сияние': 'Ужасы',
            'Десять негритят': 'Детективы',
            'Путешествие Алисы': 'Мультфильмы',
            'Золотой телёнок': 'Комедии',
        }
        result = collector.get_books_for_children()
        assert set(result) == {'Дюна', 'Путешествие Алисы', 'Золотой телёнок'}
        assert len(result) == 3

#7
    def test_add_book_in_favorites_book_in_books_genre(self, collector):
        collector.books_genre['Дюна'] = 'Фантастика'
        collector.add_book_in_favorites('Дюна')
        assert collector.favorites == ['Дюна']

    def test_add_book_in_favorites_book_not_in_books_genre(self, collector):
        collector.books_genre = {'Трудно быть богом': 'Фантастика'}
        collector.add_book_in_favorites('Золотой телёнок')
        assert collector.favorites == []

    def test_add_book_in_favorites_no_duplicates(self, collector):
        collector.books_genre['Дюна'] = 'Фантастика'
        collector.add_book_in_favorites('Дюна')
        collector.add_book_in_favorites('Дюна')
        assert collector.favorites == ['Дюна']

#8
    def test_delete_book_from_favorites_book_in_favorites(self, collector):
        collector.favorites = ['Дюна', 'Оно', 'Белые ночи']
        collector.delete_book_from_favorites('Оно')
        assert collector.favorites == ['Дюна', 'Белые ночи']

    def test_delete_book_from_favorites_book_not_exists(self, collector):
        collector.favorites = ['Дюна', 'Трудно быть богом']
        collector.delete_book_from_favorites('Властелин колец')
        assert collector.favorites == ['Дюна', 'Трудно быть богом']

#9 
    def test_get_list_of_favorites_books_when_not_empty(self, collector):
        collector.favorites = ['Дюна', 'Оно', 'Трудно быть богом']
        assert collector.get_list_of_favorites_books() == ['Дюна', 'Оно', 'Трудно быть богом']
   
    def test_get_list_of_favorites_books_after_deleting(self, collector):
        collector.favorites = ['Дюна', 'Белые ночи', 'Трудно быть богом']
        collector.favorites.remove('Белые ночи')
        assert collector.get_list_of_favorites_books() == ['Дюна', 'Трудно быть богом']












    
