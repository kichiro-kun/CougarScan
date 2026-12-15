# 🧪 Тесты CougarScan

Полное описание всех тестов проекта с указанием проверяемого поведения.

---

## 📋 test_enums.py

### TestElementType

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 1 | `test_element_type_values` | Значения всех элементов перечисления | ElementType содержит FILE, CLASS, FUNCTION, METHOD, MODULE |
| 2 | `test_element_type_iteration` | Возможность итерации по перечислению | Перечисление поддерживает итерацию |
| 3 | `test_element_type_iteration_values` | Получение значений при итерации | `.value` возвращает строковое значение |
| 4 | `test_element_type_iteration_names` | Получение имен при итерации | `.name` возвращает имя элемента |
| 5 | `test_element_type_for_loop` | Использование в цикле for | Перечисление работает в for-циклах |
| 6 | `test_element_type_rejects_invalid_value` | Отвержение невалидных значений | Перечисление не принимает произвольные строки |

### TestDependencyType

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 7 | `test_dependency_type_values` | Значения всех элементов перечисления | DependencyType содержит INHERITANCE, FUNCTION_CALL, IMPORT, USAGE |
| 8 | `test_dependency_type_iteration` | Возможность итерации по перечислению | Перечисление поддерживает итерацию |
| 9 | `test_dependency_type_iteration_values` | Получение значений при итерации | `.value` возвращает строковое значение |
| 10 | `test_dependency_type_iteration_names` | Получение имен при итерации | `.name` возвращает имя элемента |
| 11 | `test_dependency_type_for_loop` | Использование в цикле for | Перечисление работает в for-циклах |
| 12 | `test_dependency_type_rejects_invalid_value` | Отвержение невалидных значений | Перечисление не принимает произвольные строки |

---

## 📋 test_location.py

### TestLocation

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 1 | `test_location_creation_with_valid_data` | Создание с валидными данными | Location принимает путь и номер строки |
| 2 | `test_location_creation_with_empty_path_raises_error` | Пустой путь → ValueError | `file_path` не может быть пустым |
| 3 | `test_location_creation_with_negative_line_number_raises_error` | Отрицательный номер строки → ValueError | `line_number` должен быть > 0 |
| 4 | `test_location_creation_with_zero_line_number_raises_error` | Нулевой номер строки → ValueError | `line_number` должен быть > 0 |
| 5 | `test_location_equality_with_same_data` | Равенство одинаковых объектов | Два Location с одинаковыми данными равны |
| 6 | `test_location_equality_with_different_path` | Неравенство при разных путях | Разные пути → разные Location |
| 7 | `test_location_equality_with_different_line` | Неравенство при разных номерах строк | Разные номера строк → разные Location |
| 8 | `test_location_equality_with_non_location_object` | Неравенство с объектами других типов | Location не равен строкам, числам, None |
| 9 | `test_location_repr_contains_essential_info` | `__repr__` содержит путь и номер строки | Строковое представление читаемо |
| 10 | `test_location_repr_format` | Точный формат `__repr__` | Формат: `Location(file_path='...', line_number=...)` |
| 11 | `test_location_with_different_valid_paths` | Различные валидные пути | Принимает абсолютные, относительные, Windows пути |
| 12 | `test_location_with_large_line_number` | Большие номера строк | Принимает большие положительные числа |

### TestLocationHashing

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 13 | `test_location_is_hashable` | Location можно хэшировать | `hash(location)` возвращает int |
| 14 | `test_equal_locations_have_equal_hashes` | Контракт hash/eq | Равные объекты имеют равные хэши |
| 15 | `test_different_locations_have_different_hashes` | Разные хэши для разных объектов | Желательно (не гарантировано) |
| 16 | `test_hash_is_stable` | Стабильность хэша | Хэш не меняется между вызовами |
| 17 | `test_location_can_be_added_to_set` | Использование в set | Location можно добавить в множество |
| 18 | `test_location_can_be_used_as_dict_key` | Использование как ключ dict | Location можно использовать как ключ |
| 19 | `test_equal_locations_map_to_same_dict_value` | Равные объекты → одно значение | Равные Location дают доступ к одному значению |

---

## 📋 test_code_element.py

### TestCodeElementCreation

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 1 | `test_code_element_creation_with_valid_data` | Создание с валидными данными | CodeElement принимает имя, тип, локацию |
| 2 | `test_code_element_creation_with_empty_name_raises_error` | Пустое имя → ValueError | `name` не может быть пустым |
| 3 | `test_code_element_creation_with_none_name_raises_error` | None имя → TypeError | `name` не может быть None |
| 4 | `test_code_element_creation_with_invalid_type_raises_error` | Невалидный тип → TypeError | `element_type` должен быть ElementType |
| 5 | `test_code_element_creation_with_none_type_raises_error` | None тип → TypeError | `element_type` не может быть None |
| 6 | `test_code_element_creation_with_none_location_raises_error` | None локация → TypeError | `location` не может быть None |
| 7 | `test_code_element_creation_with_all_element_types` | Все значения ElementType | Принимает FILE, CLASS, FUNCTION, METHOD, MODULE |

### TestCodeElementGetters

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 8 | `test_get_name_returns_correct_value` | `get_name()` возвращает имя | Геттер работает корректно |
| 9 | `test_get_type_returns_correct_value` | `get_type()` возвращает тип | Геттер работает корректно |
| 10 | `test_get_location_returns_correct_value` | `get_location()` возвращает локацию | Геттер работает корректно |
| 11 | `test_get_location_returns_same_object` | `get_location()` возвращает тот же объект | Не создается копия |

### TestCodeElementEquality

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 12 | `test_code_element_equality_with_same_data` | Равенство одинаковых объектов | Два CodeElement с одинаковыми данными равны |
| 13 | `test_code_element_equality_with_equal_locations` | Равенство при равных Location | Равные Location → равные CodeElement |
| 14 | `test_code_element_inequality_different_name` | Неравенство при разных именах | Разные имена → разные CodeElement |
| 15 | `test_code_element_inequality_different_type` | Неравенство при разных типах | Разные типы → разные CodeElement |
| 16 | `test_code_element_inequality_different_location` | Неравенство при разных локациях | Разные локации → разные CodeElement |
| 17 | `test_code_element_inequality_with_non_code_element_object` | Неравенство с объектами других типов | CodeElement не равен строкам, числам, None |

### TestCodeElementHashing

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 18 | `test_code_element_is_hashable` | CodeElement можно хэшировать | `hash(element)` возвращает int |
| 19 | `test_equal_code_elements_have_equal_hashes` | Контракт hash/eq | Равные объекты имеют равные хэши |
| 20 | `test_different_code_elements_have_different_hashes` | Разные хэши для разных объектов | Желательно (не гарантировано) |
| 21 | `test_hash_is_stable` | Стабильность хэша | Хэш не меняется между вызовами |
| 22 | `test_code_element_can_be_added_to_set` | Использование в set | CodeElement можно добавить в множество |
| 23 | `test_code_element_can_be_used_as_dict_key` | Использование как ключ dict | CodeElement можно использовать как ключ |
| 24 | `test_equal_code_elements_map_to_same_dict_value` | Равные объекты → одно значение | Равные CodeElement дают доступ к одному значению |

### TestCodeElementRepr

| № | Тест | Что проверяет | Бизнес-правило |
|---|------|---------------|----------------|
| 25 | `test_code_element_repr_contains_essential_info` | `__repr__` содержит имя, тип, локацию | Строковое представление читаемо |
| 26 | `test_code_element_repr_format` | Точный формат `__repr__` | Формат: `CodeElement(name='...', element_type=..., location=...)` |

---

## 📋 test_source_file.py

### TestSourceFileCreation

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 1 | `test_source_file_creation_with_valid_path` | Создание с валидным путем | SourceFile принимает путь |
| 2 | `test_source_file_creation_with_empty_path_raises_error` | Пустой путь → ValueError | `path` не может быть пустым |
| 3 | `test_source_file_creation_with_none_path_raises_error` | None путь → TypeError | `path` не может быть None |
| 4 | `test_source_file_creation_with_various_paths` | Различные валидные пути | Принимает абсолютные, относительные пути |

### TestSourceFileGetters

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 5 | `test_get_path_returns_correct_value` | `get_path()` возвращает путь | Геттер работает корректно |
| 6 | `test_get_elements_returns_empty_list_initially` | Пустой список при создании | Новый файл не содержит элементов |
| 7 | `test_get_elements_returns_copy` | `get_elements()` возвращает копию | Инкапсуляция: внешние изменения не влияют |
| 8 | `test_get_elements_returns_correct_elements` | Возврат добавленных элементов | Список содержит добавленные элементы |
| 9 | `test_get_element_count_returns_correct_value` | `get_element_count()` возвращает количество | Счетчик работает корректно |

### TestSourceFileAddElement

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 10 | `test_add_element_to_source_file` | Добавление элемента | Элемент добавляется в файл |
| 11 | `test_add_multiple_elements_to_source_file` | Добавление нескольких элементов | Можно добавить много элементов |
| 12 | `test_add_none_element_raises_error` | None элемент → TypeError | Элемент не может быть None |
| 13 | `test_add_non_code_element_raises_error` | Не-CodeElement → TypeError | Элемент должен быть CodeElement |

### TestSourceFileDuplicateProtection

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 14 | `test_add_duplicate_element_raises_error` | Дубликат → ValueError | **Ключевое правило**: name + type уникальны |
| 15 | `test_add_element_with_same_name_and_type_different_location_raises_error` | Дубликат с другой локацией → ValueError | Локация не учитывается при проверке дубликатов |
| 16 | `test_add_element_with_same_name_different_type_allowed` | Same name, different type → OK | Разные типы → не дубликат |
| 17 | `test_add_element_with_different_name_same_type_allowed` | Different name, same type → OK | Разные имена → не дубликат |

### TestSourceFileSearch

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 18 | `test_get_element_by_name_returns_correct_element` | Поиск по имени | Находит элемент по имени |
| 19 | `test_get_element_by_name_not_found_returns_none` | Несуществующий элемент → None | Возвращает None, если не найден |
| 20 | `test_get_element_by_name_with_empty_name_raises_error` | Пустое имя → ValueError | Имя для поиска не может быть пустым |
| 21 | `test_get_element_by_name_with_none_raises_error` | None имя → TypeError | Имя для поиска не может быть None |
| 22 | `test_get_elements_by_type_returns_correct_elements` | Фильтрация по типу | Возвращает элементы указанного типа |
| 23 | `test_get_elements_by_type_returns_empty_list_if_not_found` | Нет элементов → пустой список | Возвращает `[]`, если нет элементов |
| 24 | `test_get_elements_by_type_with_invalid_type_raises_error` | Невалидный тип → TypeError | Тип должен быть ElementType |

### TestSourceFileIteration

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 25 | `test_len_returns_correct_count` | `len()` возвращает количество | Поддержка протокола коллекции |
| 26 | `test_iteration_over_elements` | Итерация по элементам | `for element in source_file` работает |
| 27 | `test_iteration_over_empty_source_file` | Итерация по пустому файлу | Не вызывает ошибок |
| 28 | `test_for_loop_over_elements` | Цикл for по элементам | Можно использовать for-цикл |
| 29 | `test_contains_check` | Оператор `in` | `element in source_file` работает |

### TestSourceFileEquality

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 30 | `test_source_file_equality_with_same_data` | Равенство одинаковых объектов | Два SourceFile с одинаковыми данными равны |
| 31 | `test_source_file_equality_with_same_elements` | Равенство при одинаковых элементах | Одинаковый набор элементов → равны |
| 32 | `test_source_file_inequality_different_path` | Неравенство при разных путях | Разные пути → разные SourceFile |
| 33 | `test_source_file_inequality_different_elements` | Неравенство при разных элементах | Разные элементы → разные SourceFile |
| 34 | `test_source_file_inequality_with_non_source_file_object` | Неравенство с объектами других типов | SourceFile не равен строкам, числам, None |

### TestSourceFileRepr

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 35 | `test_source_file_repr_contains_essential_info` | `__repr__` содержит путь и количество | Строковое представление читаемо |
| 36 | `test_source_file_repr_format` | Точный формат `__repr__` | Формат: `SourceFile(path='...', elements_count=N)` |
| 37 | `test_source_file_repr_with_elements` | `__repr__` обновляется при добавлении | Количество элементов отражается в repr |

---

## 📋 test_dependency.py

### TestDependencyCreation

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 1 | `test_dependency_creation_with_valid_data` | Создание с валидными данными | Dependency принимает source, target, type |
| 2 | `test_dependency_creation_with_none_source_raises_error` | None source → TypeError | `source` не может быть None |
| 3 | `test_dependency_creation_with_none_target_raises_error` | None target → TypeError | `target` не может быть None |
| 4 | `test_dependency_creation_with_invalid_type_raises_error` | Невалидный тип → TypeError | `dependency_type` должен быть DependencyType |
| 5 | `test_dependency_creation_with_none_type_raises_error` | None тип → TypeError | `dependency_type` не может быть None |
| 6 | `test_dependency_creation_with_all_dependency_types` | Все значения DependencyType | Принимает INHERITANCE, FUNCTION_CALL, IMPORT, USAGE |

### TestDependencyGetters

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 7 | `test_get_source_returns_correct_value` | `get_source()` возвращает source | Геттер работает корректно |
| 8 | `test_get_source_returns_same_object` | `get_source()` возвращает тот же объект | Не создается копия |
| 9 | `test_get_target_returns_correct_value` | `get_target()` возвращает target | Геттер работает корректно |
| 10 | `test_get_target_returns_same_object` | `get_target()` возвращает тот же объект | Не создается копия |
| 11 | `test_get_type_returns_correct_value` | `get_type()` возвращает тип | Геттер работает корректно |

### TestDependencySelfReference

| № | Тест | Что проверяет | Бизнес-правило |
|---|------|---------------|----------------|
| 12 | `test_dependency_self_reference_allowed` | Self-reference разрешён | **Ключевое правило**: source может равняться target |
| 13 | `test_dependency_self_reference_with_all_types` | Self-reference со всеми типами | Работает для всех DependencyType |

### TestDependencyEquality

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 14 | `test_dependency_equality_with_same_data` | Равенство одинаковых объектов | Два Dependency с одинаковыми данными равны |
| 15 | `test_dependency_equality_with_equal_elements` | Равенство при равных элементах | Равные source/target → равные Dependency |
| 16 | `test_dependency_inequality_different_source` | Неравенство при разных source | Разные source → разные Dependency |
| 17 | `test_dependency_inequality_different_target` | Неравенство при разных target | Разные target → разные Dependency |
| 18 | `test_dependency_inequality_different_type` | Неравенство при разных типах | Разные типы → разные Dependency |
| 19 | `test_dependency_inequality_with_non_dependency_object` | Неравенство с объектами других типов | Dependency не равен строкам, числам, None |

### TestDependencyHashing

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 20 | `test_dependency_is_hashable` | Dependency можно хэшировать | `hash(dep)` возвращает int |
| 21 | `test_equal_dependencies_have_equal_hashes` | Контракт hash/eq | Равные объекты имеют равные хэши |
| 22 | `test_different_dependencies_have_different_hashes` | Разные хэши для разных объектов | Желательно (не гарантировано) |
| 23 | `test_hash_is_stable` | Стабильность хэша | Хэш не меняется между вызовами |
| 24 | `test_dependency_can_be_added_to_set` | Использование в set | Dependency можно добавить в множество |
| 25 | `test_dependency_can_be_used_as_dict_key` | Использование как ключ dict | Dependency можно использовать как ключ |
| 26 | `test_equal_dependencies_map_to_same_dict_value` | Равные объекты → одно значение | Равные Dependency дают доступ к одному значению |

### TestDependencyRepr

| № | Тест | Что проверяет | Бизнес-правило |
|---|------|---------------|----------------|
| 27 | `test_dependency_repr_contains_essential_info` | `__repr__` содержит source, target, type | Строковое представление читаемо |
| 28 | `test_dependency_repr_format` | Точный формат `__repr__` | Формат: `Dependency(source=..., target=..., dependency_type=...)` |

---

## 📋 test_metric.py

### TestMetricCreation

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 1 | `test_metric_creation_with_valid_data` | Создание с валидными данными | Metric принимает name, value, target |
| 2 | `test_metric_creation_with_empty_name_raises_error` | Пустое имя → ValueError | `name` не может быть пустым |
| 3 | `test_metric_creation_with_none_name_raises_error` | None имя → TypeError | `name` не может быть None |
| 4 | `test_metric_creation_with_negative_value_raises_error` | Отрицательное значение → ValueError | `value` должно быть >= 0 |
| 5 | `test_metric_creation_with_none_value_raises_error` | None значение → TypeError | `value` не может быть None |
| 6 | `test_metric_creation_with_boolean_true_value_raises_error` | Boolean True → TypeError | **Ключевое правило**: метрика — число, не bool |
| 7 | `test_metric_creation_with_boolean_false_value_raises_error` | Boolean False → TypeError | **Ключевое правило**: метрика — число, не bool |
| 8 | `test_metric_creation_with_string_value_raises_error` | Строковое значение → TypeError | `value` должно быть числом |
| 9 | `test_metric_creation_with_none_target_raises_error` | None target → TypeError | `target_element` не может быть None |
| 10 | `test_metric_creation_with_non_code_element_target_raises_error` | Не-CodeElement → TypeError | `target_element` должен быть CodeElement |
| 11 | `test_metric_with_zero_value` | Нулевое значение разрешено | `value` может быть 0 |
| 12 | `test_metric_with_integer_value` | Целочисленное значение разрешено | `value` может быть int |
| 13 | `test_metric_with_large_value` | Большое значение разрешено | `value` может быть большим числом |
| 14 | `test_metric_with_various_names` | Различные валидные имена | Принимает разные названия метрик |
| 15 | `test_metric_with_different_element_types` | Применение к разным типам элементов | Можно применить к любому CodeElement |

### TestMetricGetters

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 16 | `test_get_name_returns_correct_value` | `get_name()` возвращает имя | Геттер работает корректно |
| 17 | `test_get_value_returns_correct_value` | `get_value()` возвращает значение | Геттер работает корректно |
| 18 | `test_get_target_returns_correct_value` | `get_target()` возвращает target | Геттер работает корректно |
| 19 | `test_get_target_returns_same_object` | `get_target()` возвращает тот же объект | Не создается копия |

### TestMetricEquality

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 20 | `test_metric_equality_with_same_data` | Равенство одинаковых объектов | Два Metric с одинаковыми данными равны |
| 21 | `test_metric_equality_with_equal_targets` | Равенство при равных target | Равные target → равные Metric |
| 22 | `test_metric_inequality_different_name` | Неравенство при разных именах | Разные имена → разные Metric |
| 23 | `test_metric_inequality_different_value` | Неравенство при разных значениях | Разные значения → разные Metric |
| 24 | `test_metric_inequality_different_target` | Неравенство при разных target | Разные target → разные Metric |
| 25 | `test_metric_inequality_with_non_metric_object` | Неравенство с объектами других типов | Metric не равен строкам, числам, None |

### TestMetricHashing

| № | Тест | Что проверяет | Бизнес-правило |
| --- | ------ | --------------- | ---------------- |
| 26 | `test_metric_is_hashable` | Metric можно хэшировать | `hash(metric)` возвращает int |
| 27 | `test_equal_metrics_have_equal_hashes` | Контракт hash/eq | Равные объекты имеют равные хэши |
| 28 | `test_different_metrics_have_different_hashes` | Разные хэши для разных объектов | Желательно (не гарантировано) |
| 29 | `test_hash_is_stable` | Стабильность хэша | Хэш не меняется между вызовами |
| 30 | `test_metric_can_be_added_to_set` | Использование в set | Metric можно добавить в множество |
| 31 | `test_metric_can_be_used_as_dict_key` | Использование как ключ dict | Metric можно использовать как ключ |
| 32 | `test_equal_metrics_map_to_same_dict_value` | Равные объекты → одно значение | Равные Metric дают доступ к одному значению |

### TestMetricRepr

| № | Тест | Что проверяет | Бизнес-правило |
|---|------|---------------|----------------|
| 33 | `test_metric_repr_contains_essential_info` | `__repr__` содержит имя, значение, target | Строковое представление читаемо |
| 34 | `test_metric_repr_format` | Точный формат `__repr__` | Формат: `Metric(name='...', value=..., target=...)` |

---

## 📋 test_domain_integration.py

### TestFileWithElementsAndMetrics

| № | Тест | Что проверяет | Сценарий |
| --- | ------ | --------------- | ---------- |
| 1 | `test_file_contains_all_added_elements` | Файл содержит все добавленные элементы | Добавление элементов в файл |
| 2 | `test_elements_can_be_found_by_name` | Поиск элементов по имени | Поиск в файле |
| 3 | `test_elements_can_be_filtered_by_type` | Фильтрация элементов по типу | Фильтрация в файле |
| 4 | `test_metrics_can_be_applied_to_elements` | Применение метрик к элементам | Метрики для элементов |
| 5 | `test_different_metrics_for_different_elements` | Разные метрики для разных элементов | Множественные метрики |
| 6 | `test_metrics_collection_for_file` | Коллекция метрик для файла | Агрегация метрик (сумма, максимум) |

### TestDependencyGraph

| № | Тест | Что проверяет | Сценарий |
| --- | ------ | --------------- | ---------- |
| 7 | `test_build_dependency_graph` | Построение графа зависимостей | Создание зависимостей |
| 8 | `test_find_root_elements` | Нахождение корневых элементов | Анализ графа: roots |
| 9 | `test_find_leaf_elements` | Нахождение листовых элементов | Анализ графа: leaves |
| 10 | `test_find_direct_dependencies` | Прямые зависимости элемента | Анализ графа: outgoing edges |
| 11 | `test_find_dependents` | Зависимые элементы | Анализ графа: incoming edges |
| 12 | `test_cyclic_dependency_detection` | Обнаружение циклических зависимостей | Анализ графа: cycles |
| 13 | `test_dependency_types_in_graph` | Разные типы зависимостей в графе | Типизация зависимостей |
| 14 | `test_unique_dependencies_in_set` | Уникальность зависимостей в set | Множество зависимостей |

### TestProjectStructureAnalysis

| № | Тест | Что проверяет | Сценарий |
| --- | ------ | --------------- | ---------- |
| 15 | `test_project_contains_multiple_files` | Проект содержит несколько файлов | Структура проекта |
| 16 | `test_total_element_count_across_project` | Общее количество элементов | Агрегация по проекту |
| 17 | `test_find_element_across_project` | Поиск элемента по всем файлам | Глобальный поиск |
| 18 | `test_cross_file_dependencies` | Зависимости между файлами | Cross-file анализ |
| 19 | `test_elements_grouped_by_type_across_project` | Группировка по типу во всем проекте | Глобальная фильтрация |
| 20 | `test_project_metrics_aggregation` | Агрегация метрик по проекту | Сумма, среднее, максимум |

### TestAggregatedMetrics

| № | Тест | Что проверяет | Сценарий |
| --- | ------ | --------------- | ---------- |
| 21 | `test_sum_of_metrics_for_file` | Сумма метрик для файла | Агрегация: сумма |
| 22 | `test_average_metric_value` | Среднее значение метрики | Агрегация: среднее |
| 23 | `test_find_elements_above_threshold` | Элементы выше порога | Пороговые значения |
| 24 | `test_find_element_with_max_metric` | Элемент с максимальным значением | Агрегация: максимум |
| 25 | `test_find_element_with_min_metric` | Элемент с минимальным значением | Агрегация: минимум |
| 26 | `test_metrics_distribution_by_percentiles` | Распределение по процентилям | Статистика: процентили |
| 27 | `test_multiple_metrics_per_element` | Несколько метрик на элемент | Множественные метрики |
| 28 | `test_metric_consistency_across_elements` | Согласованность метрик | Валидация метрик |

### TestEdgeCases

| № | Тест | Что проверяет | Сценарий |
| --- | ------ | --------------- | ---------- |
| 29 | `test_empty_file_with_no_elements` | Пустой файл без элементов | Граничный случай: пустота |
| 30 | `test_file_with_single_element` | Файл с единственным элементом | Граничный случай: один элемент |
| 31 | `test_self_referencing_dependency_in_file` | Self-referencing зависимость | Граничный случай: рекурсия |
| 32 | `test_metric_with_zero_value_in_analysis` | Метрика с нулевым значением | Граничный случай: ноль |
| 33 | `test_large_project_simulation` | Симуляция большого проекта | Масштабируемость |

---

## 🎯 Ключевые бизнес-правила

### Location

- ✅ `file_path` не может быть пустым
- ✅ `line_number` должен быть положительным (> 0)

### CodeElement

- ✅ `name` не может быть пустым или None
- ✅ `element_type` должен быть экземпляром ElementType
- ✅ `location` не может быть None

### SourceFile

- ✅ `path` не может быть пустым или None
- ✅ **Защита от дубликатов**: name + type уникальны (location не учитывается)
- ✅ `get_elements()` возвращает копию списка (инкапсуляция)

### Dependency

- ✅ `source` и `target` должны быть CodeElement
- ✅ `dependency_type` должен быть экземпляром DependencyType
- ✅ **Self-reference разрешён** (рекурсивные зависимости)

### Metric

- ✅ `name` не может быть пустым или None
- ✅ `value` должно быть числом (int/float) и >= 0
- ✅ **Булевы значения запрещены** (метрика — это число, не истина/ложь)
- ✅ `target_element` должен быть CodeElement
