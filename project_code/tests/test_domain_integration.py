# -*- coding: utf-8 -*-

"""
Интеграционные тесты Domain слоя.

Проверяют взаимодействие всех сущностей в реальных сценариях:
- Создание файлов с элементами и метриками
- Построение графа зависимостей
- Анализ структуры проекта
- Подсчет агрегированных метрик
"""


__author__ = 'kichiro-kun (Kei)'
__version__ = '0.1.0'


# =======================================================================================
import unittest
from typing import Optional

from project_code.domain.code_element import CodeElement
from project_code.domain.dependency import Dependency
from project_code.domain.enums import DependencyType, ElementType
from project_code.domain.location import Location
from project_code.domain.metric import Metric
from project_code.domain.source_file import SourceFile


# _______________________________________________________________________________________
class TestFileWithElementsAndMetrics(unittest.TestCase):
    """Сценарий 1: Создание файла с элементами и метриками"""

    # -----------------------------------------------------------------------------------
    def setUp(self) -> None:
        self.source_file: SourceFile = SourceFile(path="/project/utils.py")

        self.helper_function: CodeElement = CodeElement(
            name="helper",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/utils.py", line_number=5)
        )
        self.main_function: CodeElement = CodeElement(
            name="main",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/utils.py", line_number=15)
        )
        self.utils_class: CodeElement = CodeElement(
            name="Utils",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/utils.py", line_number=25)
        )

        self.source_file.add_element(element=self.helper_function)
        self.source_file.add_element(element=self.main_function)
        self.source_file.add_element(element=self.utils_class)

    # -----------------------------------------------------------------------------------
    def test_file_contains_all_added_elements(self) -> None:
        """
        Файл должен содержать все добавленные элементы
        """
        self.assertEqual(first=self.source_file.get_element_count(), second=3)

        elements: list[CodeElement] = self.source_file.get_elements()

        self.assertIn(member=self.helper_function, container=elements)
        self.assertIn(member=self.main_function, container=elements)
        self.assertIn(member=self.utils_class, container=elements)

    # -----------------------------------------------------------------------------------
    def test_elements_can_be_found_by_name(self) -> None:
        """
        Элементы должны быть доступны по имени
        """
        found: Optional[CodeElement] = self.source_file.get_element_by_name(name="helper")
        self.assertEqual(first=found, second=self.helper_function)

        found = self.source_file.get_element_by_name(name="Utils")
        self.assertEqual(first=found, second=self.utils_class)

    # -----------------------------------------------------------------------------------
    def test_elements_can_be_filtered_by_type(self) -> None:
        """
        Элементы должны фильтроваться по типу
        """
        functions: list[CodeElement] = self.source_file.get_elements_by_type(
            element_type=ElementType.FUNCTION
        )
        self.assertEqual(first=len(functions), second=2)
        self.assertIn(member=self.helper_function, container=functions)
        self.assertIn(member=self.main_function, container=functions)

        classes: list[CodeElement] = self.source_file.get_elements_by_type(
            element_type=ElementType.CLASS
        )
        self.assertEqual(first=len(classes), second=1)
        self.assertIn(member=self.utils_class, container=classes)

    # -----------------------------------------------------------------------------------
    def test_metrics_can_be_applied_to_elements(self) -> None:
        """
        Метрики можно применять к элементам файла
        """
        loc_metric: Metric = Metric(
            name="Lines of Code",
            value=42.0,
            target_element=self.main_function
        )
        complexity_metric: Metric = Metric(
            name="Cyclomatic Complexity",
            value=5.0,
            target_element=self.main_function
        )

        self.assertEqual(first=loc_metric.get_value(), second=42.0)
        self.assertEqual(first=complexity_metric.get_value(), second=5.0)
        self.assertEqual(first=loc_metric.get_target(), second=self.main_function)

    # -----------------------------------------------------------------------------------
    def test_different_metrics_for_different_elements(self) -> None:
        """
        Разные элементы могут иметь разные метрики
        """
        metrics: list[Metric] = [
            Metric(name="LOC", value=10.0, target_element=self.helper_function),
            Metric(name="LOC", value=42.0, target_element=self.main_function),
            Metric(name="LOC", value=100.0, target_element=self.utils_class),
            Metric(name="Complexity", value=2.0, target_element=self.helper_function),
            Metric(name="Complexity", value=5.0, target_element=self.main_function),
            Metric(name="Complexity", value=1.0, target_element=self.utils_class),
        ]

        self.assertEqual(first=len(metrics), second=6)

        helper_metrics: list[Metric] = [
            m for m in metrics if m.get_target() == self.helper_function
        ]
        self.assertEqual(first=len(helper_metrics), second=2)

    # -----------------------------------------------------------------------------------
    def test_metrics_collection_for_file(self) -> None:
        """
        Коллекция метрик для всех элементов файла
        """
        all_metrics: list[Metric] = [
            Metric(name="LOC", value=10.0, target_element=self.helper_function),
            Metric(name="LOC", value=42.0, target_element=self.main_function),
            Metric(name="LOC", value=100.0, target_element=self.utils_class),
        ]

        total_loc: float = sum(m.get_value() for m in all_metrics)
        self.assertEqual(first=total_loc, second=152.0)

        max_metric: Metric = max(all_metrics, key=lambda m: m.get_value())
        self.assertEqual(first=max_metric.get_target(), second=self.utils_class)
        self.assertEqual(first=max_metric.get_value(), second=100.0)


# _______________________________________________________________________________________
class TestDependencyGraph(unittest.TestCase):
    """
    Сценарий 2: Построение графа зависимостей
    """

    # -----------------------------------------------------------------------------------
    def setUp(self) -> None:
        self.source_file: SourceFile = SourceFile(path="/project/app.py")

        self.controller: CodeElement = CodeElement(
            name="UserController",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/app.py", line_number=10)
        )
        self.service: CodeElement = CodeElement(
            name="UserService",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/app.py", line_number=30)
        )
        self.repository: CodeElement = CodeElement(
            name="UserRepository",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/app.py", line_number=50)
        )
        self.model: CodeElement = CodeElement(
            name="User",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/app.py", line_number=70)
        )

        self.source_file.add_element(element=self.controller)
        self.source_file.add_element(element=self.service)
        self.source_file.add_element(element=self.repository)
        self.source_file.add_element(element=self.model)

    # -----------------------------------------------------------------------------------
    def test_build_dependency_graph(self) -> None:
        """
        Построение графа зависимостей между элементами
        """
        dependencies: list[Dependency] = [
            Dependency(
                source=self.controller,
                target=self.service,
                dependency_type=DependencyType.USAGE
            ),
            Dependency(
                source=self.service,
                target=self.repository,
                dependency_type=DependencyType.USAGE
            ),
            Dependency(
                source=self.repository,
                target=self.model,
                dependency_type=DependencyType.USAGE
            ),
        ]

        self.assertEqual(first=len(dependencies), second=3)

        for dep in dependencies:
            self.assertIsInstance(obj=dep, cls=Dependency)
            self.assertIsNotNone(obj=dep.get_source())
            self.assertIsNotNone(obj=dep.get_target())

    # -----------------------------------------------------------------------------------
    def test_find_root_elements(self) -> None:
        """
        Нахождение корневых элементов (от которых зависят, но которые ни от чего не зависят)
        """
        dependencies: list[Dependency] = [
            Dependency(source=self.controller, target=self.service, dependency_type=DependencyType.USAGE),
            Dependency(source=self.service, target=self.repository, dependency_type=DependencyType.USAGE),
            Dependency(source=self.repository, target=self.model, dependency_type=DependencyType.USAGE),
        ]

        all_targets: set[CodeElement] = {dep.get_target() for dep in dependencies}
        all_sources: set[CodeElement] = {dep.get_source() for dep in dependencies}

        roots: set[CodeElement] = all_sources - all_targets
        self.assertEqual(first=len(roots), second=1)
        self.assertIn(member=self.controller, container=roots)

    # -----------------------------------------------------------------------------------
    def test_find_leaf_elements(self) -> None:
        """
        Нахождение листовых элементов (которые ни от чего не зависят)
        """
        dependencies: list[Dependency] = [
            Dependency(source=self.controller, target=self.service, dependency_type=DependencyType.USAGE),
            Dependency(source=self.service, target=self.repository, dependency_type=DependencyType.USAGE),
            Dependency(source=self.repository, target=self.model, dependency_type=DependencyType.USAGE),
        ]

        all_sources: set[CodeElement] = {dep.get_source() for dep in dependencies}
        all_targets: set[CodeElement] = {dep.get_target() for dep in dependencies}

        leaves: set[CodeElement] = all_targets - all_sources
        self.assertEqual(first=len(leaves), second=1)
        self.assertIn(member=self.model, container=leaves)

    # -----------------------------------------------------------------------------------
    def test_find_direct_dependencies(self) -> None:
        """
        Нахождение прямых зависимостей элемента
        """
        dependencies: list[Dependency] = [
            Dependency(source=self.controller, target=self.service, dependency_type=DependencyType.USAGE),
            Dependency(source=self.controller, target=self.model, dependency_type=DependencyType.IMPORT),
            Dependency(source=self.service, target=self.repository, dependency_type=DependencyType.USAGE),
        ]

        controller_deps: list[Dependency] = [
            dep for dep in dependencies if dep.get_source() == self.controller
        ]
        self.assertEqual(first=len(controller_deps), second=2)

    # -----------------------------------------------------------------------------------
    def test_find_dependents(self) -> None:
        """
        Нахождение элементов, которые зависят от данного
        """
        dependencies: list[Dependency] = [
            Dependency(source=self.controller, target=self.service, dependency_type=DependencyType.USAGE),
            Dependency(source=self.service, target=self.repository, dependency_type=DependencyType.USAGE),
            Dependency(source=self.controller, target=self.repository, dependency_type=DependencyType.USAGE),
        ]

        repository_dependents: list[Dependency] = [
            dep for dep in dependencies if dep.get_target() == self.repository
        ]
        self.assertEqual(first=len(repository_dependents), second=2)

    # -----------------------------------------------------------------------------------
    def test_cyclic_dependency_detection(self) -> None:
        """
        Обнаружение циклических зависимостей
        """
        dependencies: list[Dependency] = [
            Dependency(source=self.controller, target=self.service, dependency_type=DependencyType.USAGE),
            Dependency(source=self.service, target=self.controller, dependency_type=DependencyType.USAGE),
        ]

        self.assertEqual(first=len(dependencies), second=2)

        has_cycle: bool = False
        for dep in dependencies:
            reverse_deps: list[Dependency] = [
                d for d in dependencies
                if d.get_source() == dep.get_target() and d.get_target() == dep.get_source()
            ]
            if reverse_deps:
                has_cycle = True
                break

        self.assertTrue(expr=has_cycle)

    # -----------------------------------------------------------------------------------
    def test_dependency_types_in_graph(self) -> None:
        """
        Граф может содержать зависимости разных типов
        """
        dependencies: list[Dependency] = [
            Dependency(source=self.controller, target=self.service, dependency_type=DependencyType.USAGE),
            Dependency(source=self.service, target=self.repository, dependency_type=DependencyType.IMPORT),
            Dependency(source=self.repository, target=self.model, dependency_type=DependencyType.INHERITANCE),
        ]

        usage_deps: list[Dependency] = [
            dep for dep in dependencies
            if dep.get_type() == DependencyType.USAGE
        ]
        import_deps: list[Dependency] = [
            dep for dep in dependencies
            if dep.get_type() == DependencyType.IMPORT
        ]
        inheritance_deps: list[Dependency] = [
            dep for dep in dependencies
            if dep.get_type() == DependencyType.INHERITANCE
        ]

        self.assertEqual(first=len(usage_deps), second=1)
        self.assertEqual(first=len(import_deps), second=1)
        self.assertEqual(first=len(inheritance_deps), second=1)

    # -----------------------------------------------------------------------------------
    def test_unique_dependencies_in_set(self) -> None:
        """
        Множество зависимостей не содержит дубликатов
        """
        dep1: Dependency = Dependency(
            source=self.controller, target=self.service, dependency_type=DependencyType.USAGE
        )
        dep2: Dependency = Dependency(
            source=self.controller, target=self.service, dependency_type=DependencyType.USAGE
        )
        dep3: Dependency = Dependency(
            source=self.controller, target=self.service, dependency_type=DependencyType.IMPORT
        )

        unique_deps: set[Dependency] = {dep1, dep2, dep3}
        self.assertEqual(first=len(unique_deps), second=2)


# _______________________________________________________________________________________
class TestProjectStructureAnalysis(unittest.TestCase):
    """
    Сценарий 3: Анализ структуры проекта (несколько файлов)
    """

    # -----------------------------------------------------------------------------------
    def setUp(self) -> None:
        self.models_file: SourceFile = SourceFile(path="/project/models.py")
        self.services_file: SourceFile = SourceFile(path="/project/services.py")
        self.controllers_file: SourceFile = SourceFile(path="/project/controllers.py")

        self.user_model: CodeElement = CodeElement(
            name="User",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/models.py", line_number=5)
        )
        self.order_model: CodeElement = CodeElement(
            name="Order",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/models.py", line_number=20)
        )

        self.user_service: CodeElement = CodeElement(
            name="UserService",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/services.py", line_number=10)
        )
        self.order_service: CodeElement = CodeElement(
            name="OrderService",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/services.py", line_number=30)
        )

        self.user_controller: CodeElement = CodeElement(
            name="UserController",
            element_type=ElementType.CLASS,
            location=Location(file_path="/project/controllers.py", line_number=5)
        )

        self.models_file.add_element(element=self.user_model)
        self.models_file.add_element(element=self.order_model)
        self.services_file.add_element(element=self.user_service)
        self.services_file.add_element(element=self.order_service)
        self.controllers_file.add_element(element=self.user_controller)

        self.project_files: list[SourceFile] = [
            self.models_file,
            self.services_file,
            self.controllers_file,
        ]

    # -----------------------------------------------------------------------------------
    def test_project_contains_multiple_files(self) -> None:
        """
        Проект содержит несколько файлов
        """
        self.assertEqual(first=len(self.project_files), second=3)

        paths: list[str] = [f.get_path() for f in self.project_files]
        self.assertIn(member="/project/models.py", container=paths)
        self.assertIn(member="/project/services.py", container=paths)
        self.assertIn(member="/project/controllers.py", container=paths)

    # -----------------------------------------------------------------------------------
    def test_total_element_count_across_project(self) -> None:
        """
        Общее количество элементов во всех файлах проекта
        """
        total_elements: int = sum(f.get_element_count() for f in self.project_files)
        self.assertEqual(first=total_elements, second=5)

    # -----------------------------------------------------------------------------------
    def test_find_element_across_project(self) -> None:
        """
        Поиск элемента по имени во всех файлах проекта
        """
        found_file: Optional[SourceFile] = None
        found_element: Optional[CodeElement] = None

        for source_file in self.project_files:
            element: Optional[CodeElement] = source_file.get_element_by_name(name="UserService")
            if element is not None:
                found_file = source_file
                found_element = element
                break

        self.assertIsNotNone(obj=found_file)
        self.assertEqual(first=found_file, second=self.services_file)
        self.assertEqual(first=found_element, second=self.user_service)

    # -----------------------------------------------------------------------------------
    def test_cross_file_dependencies(self) -> None:
        """
        Зависимости между элементами из разных файлов
        """
        dependencies: list[Dependency] = [
            Dependency(
                source=self.user_controller,
                target=self.user_service,
                dependency_type=DependencyType.USAGE
            ),
            Dependency(
                source=self.user_service,
                target=self.user_model,
                dependency_type=DependencyType.USAGE
            ),
            Dependency(
                source=self.order_service,
                target=self.order_model,
                dependency_type=DependencyType.USAGE
            ),
        ]

        cross_file_deps: list[Dependency] = [
            dep for dep in dependencies
            if dep.get_source().get_location().get_file_path()
            != dep.get_target().get_location().get_file_path()
        ]

        self.assertEqual(first=len(cross_file_deps), second=3)

    # -----------------------------------------------------------------------------------
    def test_elements_grouped_by_type_across_project(self) -> None:
        """
        Группировка элементов по типу во всем проекте
        """
        all_classes: list[CodeElement] = []
        for source_file in self.project_files:
            all_classes.extend(
                source_file.get_elements_by_type(element_type=ElementType.CLASS)
            )

        self.assertEqual(first=len(all_classes), second=5)

    # -----------------------------------------------------------------------------------
    def test_project_metrics_aggregation(self) -> None:
        """
        Агрегация метрик по всему проекту
        """
        all_metrics: list[Metric] = [
            Metric(name="LOC", value=50.0, target_element=self.user_model),
            Metric(name="LOC", value=80.0, target_element=self.order_model),
            Metric(name="LOC", value=120.0, target_element=self.user_service),
            Metric(name="LOC", value=90.0, target_element=self.order_service),
            Metric(name="LOC", value=60.0, target_element=self.user_controller),
        ]

        total_loc: float = sum(m.get_value() for m in all_metrics)
        self.assertEqual(first=total_loc, second=400.0)

        avg_loc: float = total_loc / len(all_metrics)
        self.assertEqual(first=avg_loc, second=80.0)

        max_metric: Metric = max(all_metrics, key=lambda m: m.get_value())
        self.assertEqual(first=max_metric.get_target(), second=self.user_service)
        self.assertEqual(first=max_metric.get_value(), second=120.0)


# _______________________________________________________________________________________
class TestAggregatedMetrics(unittest.TestCase):
    """
    Сценарий 4: Подсчет агрегированных метрик
    """

    # -----------------------------------------------------------------------------------
    def setUp(self) -> None:
        self.source_file: SourceFile = SourceFile(path="/project/complex.py")

        self.simple_function: CodeElement = CodeElement(
            name="simple_func",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/complex.py", line_number=5)
        )
        self.complex_function: CodeElement = CodeElement(
            name="complex_func",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/complex.py", line_number=20)
        )
        self.medium_function: CodeElement = CodeElement(
            name="medium_func",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/complex.py", line_number=40)
        )

        self.source_file.add_element(element=self.simple_function)
        self.source_file.add_element(element=self.complex_function)
        self.source_file.add_element(element=self.medium_function)

    # -----------------------------------------------------------------------------------
    def test_sum_of_metrics_for_file(self) -> None:
        """
        Сумма метрик для всех элементов файла
        """
        metrics: list[Metric] = [
            Metric(name="LOC", value=10.0, target_element=self.simple_function),
            Metric(name="LOC", value=50.0, target_element=self.complex_function),
            Metric(name="LOC", value=25.0, target_element=self.medium_function),
        ]

        total: float = sum(m.get_value() for m in metrics)
        self.assertEqual(first=total, second=85.0)

    # -----------------------------------------------------------------------------------
    def test_average_metric_value(self) -> None:
        """
        Среднее значение метрики по файлу
        """
        metrics: list[Metric] = [
            Metric(name="Complexity", value=2.0, target_element=self.simple_function),
            Metric(name="Complexity", value=15.0, target_element=self.complex_function),
            Metric(name="Complexity", value=7.0, target_element=self.medium_function),
        ]

        average: float = sum(m.get_value() for m in metrics) / len(metrics)
        self.assertAlmostEqual(first=average, second=8.0)

    # -----------------------------------------------------------------------------------
    def test_find_elements_above_threshold(self) -> None:
        """
        Поиск элементов с метрикой выше порога
        """
        metrics: dict[CodeElement, float] = {
            self.simple_function: 2.0,
            self.complex_function: 15.0,
            self.medium_function: 7.0,
        }

        threshold: float = 10.0
        above_threshold: list[CodeElement] = [
            element for element, value in metrics.items()
            if value > threshold
        ]

        self.assertEqual(first=len(above_threshold), second=1)
        self.assertIn(member=self.complex_function, container=above_threshold)

    # -----------------------------------------------------------------------------------
    def test_find_element_with_max_metric(self) -> None:
        """
        Поиск элемента с максимальным значением метрики
        """
        metrics: list[Metric] = [
            Metric("Complexity", value=2.0, target_element=self.simple_function),
            Metric(name="Complexity", value=15.0, target_element=self.complex_function),
            Metric(name="Complexity", value=7.0, target_element=self.medium_function),
        ]

        max_metric: Metric = max(metrics, key=lambda m: m.get_value())
        self.assertEqual(first=max_metric.get_target(), second=self.complex_function)
        self.assertEqual(first=max_metric.get_value(), second=15.0)

    # -----------------------------------------------------------------------------------
    def test_find_element_with_min_metric(self) -> None:
        """
        Поиск элемента с минимальным значением метрики
        """
        metrics: list[Metric] = [
            Metric(name="Complexity", value=2.0, target_element=self.simple_function),
            Metric(name="Complexity", value=15.0, target_element=self.complex_function),
            Metric(name="Complexity", value=7.0, target_element=self.medium_function),
        ]

        min_metric: Metric = min(metrics, key=lambda m: m.get_value())
        self.assertEqual(first=min_metric.get_target(), second=self.simple_function)
        self.assertEqual(first=min_metric.get_value(), second=2.0)

    # -----------------------------------------------------------------------------------
    def test_metrics_distribution_by_percentiles(self) -> None:
        """
        Распределение метрик по процентилям
        """
        values: list[float] = [2.0, 7.0, 15.0, 20.0, 30.0]
        sorted_values: list[float] = sorted(values)

        median: float = sorted_values[len(sorted_values) // 2]
        self.assertEqual(first=median, second=15.0)

        p75: float = sorted_values[int(len(sorted_values) * 0.75)]
        self.assertEqual(first=p75, second=20.0)

    # -----------------------------------------------------------------------------------
    def test_multiple_metrics_per_element(self) -> None:
        """
        Несколько метрик для одного элемента
        """
        metrics: list[Metric] = [
            Metric(name="LOC", value=50.0, target_element=self.complex_function),
            Metric(name="Complexity", value=15.0, target_element=self.complex_function),
            Metric(name="Parameters", value=5.0, target_element=self.complex_function),
            Metric(name="Nesting", value=4.0, target_element=self.complex_function),
        ]

        self.assertEqual(first=len(metrics), second=4)

        metric_names: set[str] = {m.get_name() for m in metrics}
        self.assertEqual(first=len(metric_names), second=4)
        self.assertIn(member="LOC", container=metric_names)
        self.assertIn(member="Complexity", container=metric_names)

    # -----------------------------------------------------------------------------------
    def test_metric_consistency_across_elements(self) -> None:
        """
        Согласованность метрик между элементами
        """
        metrics: list[Metric] = [
            Metric(name="LOC", value=10.0, target_element=self.simple_function),
            Metric(name="LOC", value=50.0, target_element=self.complex_function),
            Metric(name="LOC", value=25.0, target_element=self.medium_function),
        ]

        total_loc: float = sum(m.get_value() for m in metrics)
        self.assertGreater(total_loc, 0)

        for metric in metrics:
            self.assertGreaterEqual(metric.get_value(), 0)
            self.assertLessEqual(metric.get_value(), total_loc)


# _______________________________________________________________________________________
class TestEdgeCases(unittest.TestCase):
    """
    Тестирование граничных случаев интеграции
    """

    # -----------------------------------------------------------------------------------
    def test_empty_file_with_no_elements(self) -> None:
        """
        Пустой файл без элементов
        """
        empty_file: SourceFile = SourceFile(path="/project/empty.py")

        self.assertEqual(first=empty_file.get_element_count(), second=0)
        self.assertEqual(first=len(empty_file.get_elements()), second=0)
        self.assertIsNone(obj=empty_file.get_element_by_name(name="anything"))

    # -----------------------------------------------------------------------------------
    def test_file_with_single_element(self) -> None:
        """
        Файл с единственным элементом
        """
        source_file: SourceFile = SourceFile(path="/project/single.py")
        element: CodeElement = CodeElement(
            name="only_one",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/single.py", line_number=1)
        )
        source_file.add_element(element)

        self.assertEqual(first=source_file.get_element_count(), second=1)
        self.assertEqual(first=source_file.get_element_by_name(name="only_one"), second=element)

    # -----------------------------------------------------------------------------------
    def test_self_referencing_dependency_in_file(self) -> None:
        """
        Self-referencing зависимость внутри файла
        """
        source_file: SourceFile = SourceFile(path="/project/recursive.py")
        recursive_func: CodeElement = CodeElement(
            name="factorial",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/recursive.py", line_number=5)
        )
        source_file.add_element(element=recursive_func)

        dependency: Dependency = Dependency(
            source=recursive_func,
            target=recursive_func,
            dependency_type=DependencyType.FUNCTION_CALL
        )

        self.assertEqual(first=dependency.get_source(), second=dependency.get_target())
        self.assertEqual(first=dependency.get_source(), second=recursive_func)

    # -----------------------------------------------------------------------------------
    def test_metric_with_zero_value_in_analysis(self) -> None:
        """
        Метрика с нулевым значением в анализе
        """
        element: CodeElement = CodeElement(
            name="empty_func",
            element_type=ElementType.FUNCTION,
            location=Location(file_path="/project/file.py", line_number=1)
        )
        metric: Metric = Metric(name="LOC", value=0.0, target_element=element)

        self.assertEqual(first=metric.get_value(), second=0.0)

        metrics: list[Metric] = [
            Metric(name="LOC", value=0.0, target_element=element),
            Metric(name="LOC", value=10.0, target_element=element),
        ]
        total: float = sum(m.get_value() for m in metrics)
        self.assertEqual(first=total, second=10.0)

    # -----------------------------------------------------------------------------------
    def test_large_project_simulation(self) -> None:
        """
        Симуляция большого проекта
        """
        files: list[SourceFile] = []
        all_elements: list[CodeElement] = []
        all_dependencies: list[Dependency] = []

        for file_index in range(5):
            source_file: SourceFile = SourceFile(
                path=f"/project/module_{file_index}.py"
            )
            for elem_index in range(3):
                element: CodeElement = CodeElement(
                    name=f"func_{file_index}_{elem_index}",
                    element_type=ElementType.FUNCTION,
                    location=Location(
                        file_path=f"/project/module_{file_index}.py",
                        line_number=elem_index * 10 + 1
                    )
                )
                source_file.add_element(element)
                all_elements.append(element)

            files.append(source_file)

        for i in range(len(all_elements) - 1):
            dependency: Dependency = Dependency(
                source=all_elements[i],
                target=all_elements[i + 1],
                dependency_type=DependencyType.USAGE
            )
            all_dependencies.append(dependency)

        self.assertEqual(first=len(files), second=5)
        self.assertEqual(first=len(all_elements), second=15)
        self.assertEqual(first=len(all_dependencies), second=14)

        total_elements: int = sum(f.get_element_count() for f in files)
        self.assertEqual(first=total_elements, second=15)


if __name__ == '__main__':
    unittest.main()
