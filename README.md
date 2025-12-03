
1) Тесты для метода add_new_book:
test_add_new_book_valid_names - проверяет добавление книг с корректными названиями
test_add_new_book_invalid_names - проверяет, что книги с некорректными названиями не добавляются (пустая строка, превышение длины, пробелы)
test_add_new_book_already_in_list - проверяет невозможность добавления одной и той же книги больше одного раза
2) Тесты для set_book_genre:
test_set_book_genre_valid_book_and_genre - проверяет установку допустимых жанров для книг, которые есть в books_genre 
test_set_book_genre_invalid_genre - проверяет, что недопустимые жанры не устанавливаются
3) Тесты для get_book_genre:
test_get_book_genre_book_without_genre - проверяет получение пустого жанра для книги без указанного жанра
test_get_book_genre_book_with_genre - проверяет получение жанра для книги, для которой указан жанр
4) Тесты для метода get_books_with_specific_genre:
test_get_books_with_specific_genre_one_book - проверяет получение одной книги по жанру
test_get_books_with_specific_genre_valid_genres - проверяет получение книг для всех допустимых жанров
test_get_books_with_specific_genre_multiple_books_of_one_genre - проверяет получение нескольких книг одного жанра
5) Тесты для метода get_books_genre:
test_get_books_genre_empty - проверяет получение пустого словаря при отсутствии книг
test_get_books_genre_one_book - проверяет получение словаря с одной книгой
test_get_books_genre_multiple_books - проверяет получение словаря с несколькими книгами
6) Тесты для метода get_books_for_children:
test_get_books_for_children_books_without_genre - проверяет, что книги без жанра не подходят для детей
test_get_books_for_children_mixed_genres - проверяет фильтрацию книг по возрастному рейтингу (только без рейтинга)
7) Тесты для метода add_book_in_favorites:
test_add_book_in_favorites_book_in_books_genre - проверяет добавление имеющейся книги в избранное
test_add_book_in_favorites_book_not_in_books_genre - проверяет невозможность добавления книги, которой нет в books_genre
test_add_book_in_favorites_no_duplicates - gроверяет, что в избранное нельзя добавить одну и ту же книгу больше одного раза
8) Тесты для метода delete_book_from_favorites:
test_delete_book_from_favorites_book_in_favorites - проверяет удаление книги из избранного
test_delete_book_from_favorites_book_not_exists - проверяет работу метода при удалении книги, которой нет в избранном
9) Тесты для метода get_list_of_favorites_books:
test_get_list_of_favorites_books_when_not_empty - проверяет получение списка избранных книг
test_get_list_of_favorites_books_after_deleting - проверяет актуальность списка после удаления





