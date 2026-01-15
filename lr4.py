1. Класс для представления графа
	
from collections import deque, defaultdict
from typing import Dict, List, Set, Optional, Tuple

class Graph:
    """Класс для представления графа с использованием списка смежности."""
    
    def __init__(self, directed: bool = False):
        """
        Инициализация графа.
        
        Args:
            directed: Если True, граф ориентированный, иначе - неориентированный
        """
        self.adj_list: Dict[str, List[str]] = defaultdict(list)
        self.directed = directed
    
    def add_vertex(self, vertex: str) -> None:
        """Добавление вершины в граф."""
        if vertex not in self.adj_list:
            self.adj_list[vertex] = []
    
    def add_edge(self, vertex1: str, vertex2: str, weight: Optional[int] = None) -> None:
        """
        Добавление ребра между вершинами.
        
        Args:
            vertex1: Первая вершина
            vertex2: Вторая вершина
            weight: Вес ребра (опционально)
        """
        self.add_vertex(vertex1)
        self.add_vertex(vertex2)
        
        # Для невзвешенных графов просто добавляем смежность
        self.adj_list[vertex1].append(vertex2)
        
        if not self.directed:
            self.adj_list[vertex2].append(vertex1)
    
    def remove_edge(self, vertex1: str, vertex2: str) -> None:
        """Удаление ребра между вершинами."""
        if vertex1 in self.adj_list and vertex2 in self.adj_list[vertex1]:
            self.adj_list[vertex1].remove(vertex2)
            
            if not self.directed:
                self.adj_list[vertex2].remove(vertex1)
    
    def remove_vertex(self, vertex: str) -> None:
        """Удаление вершины и всех связанных с ней ребер."""
        if vertex in self.adj_list:
            # Удаляем все ребра, ведущие к этой вершине
            for v in self.adj_list:
                if vertex in self.adj_list[v]:
                    self.adj_list[v].remove(vertex)
            
            # Удаляем саму вершину
            del self.adj_list[vertex]
    
    def get_neighbors(self, vertex: str) -> List[str]:
        """Получение соседей вершины."""
        return self.adj_list.get(vertex, [])
    
    def has_vertex(self, vertex: str) -> bool:
        """Проверка существования вершины."""
        return vertex in self.adj_list
    
    def has_edge(self, vertex1: str, vertex2: str) -> bool:
        """Проверка существования ребра."""
        return vertex1 in self.adj_list and vertex2 in self.adj_list[vertex1]
    
    def get_vertices(self) -> List[str]:
        """Получение всех вершин графа."""
        return list(self.adj_list.keys())
    
    def get_edges(self) -> List[Tuple[str, str]]:
        """Получение всех ребер графа."""
        edges = []
        for vertex in self.adj_list:
            for neighbor in self.adj_list[vertex]:
                # Для неориентированных графов добавляем каждое ребро один раз
                if self.directed or (vertex, neighbor) not in edges and (neighbor, vertex) not in edges:
                    edges.append((vertex, neighbor))
        return edges
    
    def degree(self, vertex: str) -> int:
        """Вычисление степени вершины."""
        if vertex not in self.adj_list:
            return 0
        
        degree = len(self.adj_list[vertex])
        
        # Для неориентированных графов нужно учесть ребра, где вершина является конечной
        if not self.directed:
            return degree
        
        # Для ориентированных графов считаем полустепень исхода
        return degree
    
    def in_degree(self, vertex: str) -> int:
        """Вычисление полустепени захода (только для ориентированных графов)."""
        if not self.directed:
            raise ValueError("Метод in_degree применим только к ориентированным графам")
        
        count = 0
        for v in self.adj_list:
            if vertex in self.adj_list[v]:
                count += 1
        return count
    
    def out_degree(self, vertex: str) -> int:
        """Вычисление полустепени исхода (только для ориентированных графов)."""
        if not self.directed:
            raise ValueError("Метод out_degree применим только к ориентированным графам")
        
        return len(self.adj_list.get(vertex, []))
    
    def display(self) -> None:
        """Визуализация графа в виде списка смежности."""
        print("Список смежности графа:")
        for vertex in sorted(self.adj_list.keys()):
            neighbors = sorted(self.adj_list[vertex])
            print(f"{vertex}: {neighbors}")
    
    def __str__(self) -> str:
        """Строковое представление графа."""
        result = []
        for vertex in sorted(self.adj_list.keys()):
            neighbors = sorted(self.adj_list[vertex])
            result.append(f"{vertex}: {neighbors}")
        return "\n".join(result)

2. Алгоритмы обхода графа
class GraphTraversal(Graph):
    """Класс для обхода графа, наследуемый от Graph."""
    
    def dfs_recursive(self, start: str, visited: Optional[Set[str]] = None) -> List[str]:
        """
        Обход графа в глубину с использованием рекурсии.
        
        Args:
            start: Начальная вершина для обхода
            visited: Множество посещенных вершин (для рекурсии)
        
        Returns:
            Список вершин в порядке обхода
        """
        if visited is None:
            visited = set()
        
        if start not in self.adj_list:
            return []
        
        visited.add(start)
        traversal_order = [start]
        
        for neighbor in sorted(self.get_neighbors(start)):
            if neighbor not in visited:
                traversal_order.extend(self.dfs_recursive(neighbor, visited))
        
        return traversal_order
    
    def dfs_iterative(self, start: str) -> List[str]:
        """
        Обход графа в глубину с использованием стека (итеративно).
        
        Args:
            start: Начальная вершина для обхода
        
        Returns:
            Список вершин в порядке обхода
        """
        if start not in self.adj_list:
            return []
        
        visited = set()
        stack = [start]
        traversal_order = []
        
        while stack:
            vertex = stack.pop()
            
            if vertex not in visited:
                visited.add(vertex)
                traversal_order.append(vertex)
                
                # Добавляем соседей в обратном порядке для соответствия рекурсивной версии
                neighbors = sorted(self.get_neighbors(vertex), reverse=True)
                for neighbor in neighbors:
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return traversal_order
    
    def bfs(self, start: str) -> List[str]:
        """
        Обход графа в ширину с использованием очереди.
        
        Args:
            start: Начальная вершина для обхода
        
        Returns:
            Список вершин в порядке обхода
        """
        if start not in self.adj_list:
            return []
        
        visited = {start}
        queue = deque([start])
        traversal_order = []
        
        while queue:
            vertex = queue.popleft()
            traversal_order.append(vertex)
            
            for neighbor in sorted(self.get_neighbors(vertex)):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return traversal_order
    
    def find_path(self, start: str, end: str, method: str = 'bfs') -> Optional[List[str]]:
        """
        Поиск пути между двумя вершинами.
        
        Args:
            start: Начальная вершина
            end: Конечная вершина
            method: Метод поиска ('bfs' или 'dfs')
        
        Returns:
            Список вершин, образующих путь, или None если путь не найден
        """
        if start not in self.adj_list or end not in self.adj_list:
            return None
        
        if method == 'bfs':
            return self._find_path_bfs(start, end)
        elif method == 'dfs':
            return self._find_path_dfs(start, end)
        else:
            raise ValueError("Метод должен быть 'bfs' или 'dfs'")
    
    def _find_path_bfs(self, start: str, end: str) -> Optional[List[str]]:
        """Поиск пути с использованием BFS."""
        if start == end:
            return [start]
        
        visited = {start}
        queue = deque([start])
        parent = {start: None}
        
        while queue:
            vertex = queue.popleft()
            
            for neighbor in self.get_neighbors(vertex):
                if neighbor not in visited:
                    visited.add(neighbor)
                    parent[neighbor] = vertex
                    queue.append(neighbor)
                    
                    if neighbor == end:
                        # Восстанавливаем путь
                        path = []
                        current = neighbor
                        while current is not None:
                            path.append(current)
                            current = parent[current]
                        return path[::-1]
        
        return None
    
    def _find_path_dfs(self, start: str, end: str) -> Optional[List[str]]:
        """Поиск пути с использованием DFS."""
        def dfs_helper(current: str, target: str, path: List[str], visited: Set[str]) -> Optional[List[str]]:
            if current == target:
                return path + [current]
            
            visited.add(current)
            
            for neighbor in sorted(self.get_neighbors(current)):
                if neighbor not in visited:
                    result = dfs_helper(neighbor, target, path + [current], visited)
                    if result is not None:
                        return result
            
            return None
        
        return dfs_helper(start, end, [], set())
    
    def connected_components(self) -> List[List[str]]:
        """
        Поиск компонент связности в графе.
        
        Returns:
            Список компонент связности
        """
        visited = set()
        components = []
        
        for vertex in self.get_vertices():
            if vertex not in visited:
                # Используем BFS для поиска компоненты
                component = self.bfs(vertex)
                components.append(component)
                visited.update(component)
        
        return components
    
    def is_connected(self) -> bool:
        """Проверка графа на связность."""
        if not self.adj_list:
            return True
        
        components = self.connected_components()
        return len(components) == 1

3. Пример использования и демонстрация

def demonstrate_graph_operations():
    """Демонстрация работы с графом и алгоритмами обхода."""
    
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ РАБОТЫ С ГРАФОМ")
    print("=" * 50)
    
    # Создаем неориентированный граф
    print("\n1. Неориентированный граф:")
    graph = GraphTraversal(directed=False)
    
    # Добавляем вершины и ребра
    edges = [
        ('A', 'B'), ('A', 'C'), ('B', 'D'), 
        ('C', 'D'), ('C', 'E'), ('D', 'E'), ('E', 'F')
    ]
    
    for v1, v2 in edges:
        graph.add_edge(v1, v2)
    
    # Выводим информацию о графе
    graph.display()
    print(f"\nВершины: {graph.get_vertices()}")
    print(f"Ребра: {graph.get_edges()}")
    print(f"Степень вершины C: {graph.degree('C')}")
    print(f"Соседи вершины C: {graph.get_neighbors('C')}")
    
    # Обход в глубину (рекурсивный)
    print("\n2. Обход в глубину (рекурсивный) из вершины A:")
    dfs_recursive = graph.dfs_recursive('A')
    print(f"DFS (рекурсивный): {dfs_recursive}")
    
    # Обход в глубину (итеративный)
    print("\n3. Обход в глубину (итеративный) из вершины A:")
    dfs_iterative = graph.dfs_iterative('A')
    print(f"DFS (итеративный): {dfs_iterative}")
    
    # Обход в ширину
    print("\n4. Обход в ширину из вершины A:")
    bfs_result = graph.bfs('A')
    print(f"BFS: {bfs_result}")
    
    # Поиск пути
    print("\n5. Поиск пути от A до F:")
    path_bfs = graph.find_path('A', 'F', 'bfs')
    path_dfs = graph.find_path('A', 'F', 'dfs')
    print(f"Путь (BFS): {path_bfs}")
    print(f"Путь (DFS): {path_dfs}")
    
    # Компоненты связности
    print("\n6. Компоненты связности:")
    components = graph.connected_components()
    print(f"Компоненты: {components}")
    print(f"Граф связный: {graph.is_connected()}")
    
    # Создаем ориентированный граф
    print("\n" + "=" * 50)
    print("ОРИЕНТИРОВАННЫЙ ГРАФ")
    print("=" * 50)
    
    digraph = GraphTraversal(directed=True)
    
    # Добавляем ребра
    digraph.add_edge('A', 'B')
    digraph.add_edge('A', 'C')
    digraph.add_edge('B', 'D')
    digraph.add_edge('C', 'D')
    digraph.add_edge('D', 'E')
    digraph.add_edge('E', 'F')
    digraph.add_edge('F', 'A')  # Создаем цикл
    
    digraph.display()
    
    print(f"\nПолустепень исхода вершины A: {digraph.out_degree('A')}")
    print(f"Полустепень захода вершины D: {digraph.in_degree('D')}")
    
    print("\nОбход в глубину из вершины A:")
    print(f"DFS: {digraph.dfs_iterative('A')}")
    
    print("\nОбход в ширину из вершины A:")
    print(f"BFS: {digraph.bfs('A')}")

def create_city_graph():
    """Пример графа городов России."""
    
    print("\n" + "=" * 50)
    print("ГРАФ ГОРОДОВ РОССИИ")
    print("=" * 50)
    
    cities = GraphTraversal(directed=False)
    
    # Добавляем города (вершины)
    city_list = ['Москва', 'Санкт-Петербург', 'Казань', 'Екатеринбург', 
                 'Новосибирск', 'Владивосток', 'Сочи', 'Калининград']
    
    # Добавляем дороги (ребра)
    roads = [
        ('Москва', 'Санкт-Петербург'),
        ('Москва', 'Казань'),
        ('Москва', 'Екатеринбург'),
        ('Санкт-Петербург', 'Калининград'),
        ('Казань', 'Екатеринбург'),
        ('Екатеринбург', 'Новосибирск'),
        ('Новосибирск', 'Владивосток'),
        ('Москва', 'Сочи'),
        ('Сочи', 'Казань')
    ]
    
    for city1, city2 in roads:
        cities.add_edge(city1, city2)
    
    cities.display()
    
    print("\nМаршрут из Москвы во Владивосток:")
    route = cities.find_path('Москва', 'Владивосток', 'bfs')
    print(f"Самый короткий маршрут: {' → '.join(route)}")
    
    print("\nОбход всех городов из Москвы (BFS):")
    bfs_cities = cities.bfs('Москва')
    print(f"Порядок обхода: {' → '.join(bfs_cities)}")
    
    return cities

def performance_comparison():
    """Сравнение производительности DFS и BFS."""
    
    print("\n" + "=" * 50)
    print("СРАВНЕНИЕ DFS И BFS")
    print("=" * 50)
    
    # Создаем большой граф для демонстрации
    large_graph = GraphTraversal(directed=False)
    
    # Добавляем 20 вершин и связываем их в цепочку
    for i in range(20):
        large_graph.add_vertex(f'V{i}')
    
    for i in range(19):
        large_graph.add_edge(f'V{i}', f'V{i+1}')
    
    # Добавляем дополнительные связи
    large_graph.add_edge('V0', 'V5')
    large_graph.add_edge('V5', 'V10')
    large_graph.add_edge('V10', 'V15')
    
    print(f"Граф содержит {len(large_graph.get_vertices())} вершин")
    print(f"Граф содержит {len(large_graph.get_edges())} ребер")
    
    # Замеряем производительность
    import time
    
    start = time.time()
    dfs_result = large_graph.dfs_iterative('V0')
    dfs_time = time.time() - start
    
    start = time.time()
    bfs_result = large_graph.bfs('V0')
    bfs_time = time.time() - start
    
    print(f"\nDFS время: {dfs_time:.6f} секунд")
    print(f"BFS время: {bfs_time:.6f} секунд")
    
    print(f"\nDFS нашел {len(dfs_result)} вершин")
    print(f"BFS нашел {len(bfs_result)} вершин")
    
    # Анализ различий
    print("\nАнализ обходов:")
    print(f"Первый элемент одинаковый: {dfs_result[0] == bfs_result[0]}")
    print(f"Последний элемент одинаковый: {dfs_result[-1] == bfs_result[-1]}")
    
    # Проверяем, что оба обхода посетили все вершины
    print(f"DFS посетил все вершины: {set(dfs_result) == set(large_graph.get_vertices())}")
    print(f"BFS посетил все вершины: {set(bfs_result) == set(large_graph.get_vertices())}")

class GraphVisualizer(GraphTraversal):
    """Расширенный класс для визуализации графа."""
    
    def print_traversal_step_by_step(self, start: str, method: str = 'bfs') -> None:
        """
        Пошаговый вывод обхода графа.
        
        Args:
            start: Начальная вершина
            method: Метод обхода ('bfs' или 'dfs')
        """
        if start not in self.adj_list:
            print(f"Вершина {start} не найдена в графе")
            return
        
        print(f"\nПошаговый обход графа ({method.upper()}) из вершины {start}:")
        print("-" * 40)
        
        if method == 'bfs':
            self._print_bfs_step_by_step(start)
        elif method == 'dfs':
            self._print_dfs_step_by_step(start)
        else:
            print("Неизвестный метод обхода")
    
    def _print_bfs_step_by_step(self, start: str) -> None:
        """Пошаговый вывод BFS."""
        visited = {start}
        queue = deque([start])
        step = 1
        
        print(f"Шаг {step}: Начинаем с вершины {start}")
        print(f"Очередь: {list(queue)}, Посещенные: {sorted(visited)}")
        
        while queue:
            vertex = queue.popleft()
            
            step += 1
            print(f"\nШаг {step}: Обрабатываем вершину {vertex}")
            
            neighbors_to_visit = []
            for neighbor in sorted(self.get_neighbors(vertex)):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
                    neighbors_to_visit.append(neighbor)
            
            if neighbors_to_visit:
                print(f"Добавляем соседей: {neighbors_to_visit}")
            else:
                print("Нет непосещенных соседей")
            
            print(f"Очередь: {list(queue)}, Посещенные: {sorted(visited)}")
    
    def _print_dfs_step_by_step(self, start: str) -> None:
        """Пошаговый вывод DFS."""
        visited = set()
        stack = [start]
        step = 1
        
        print(f"Шаг {step}: Начинаем с вершины {start}")
        print(f"Стек: {stack}, Посещенные: {sorted(visited)}")
        
        while stack:
            vertex = stack.pop()
            
            if vertex not in visited:
                step += 1
                print(f"\nШаг {step}: Посещаем вершину {vertex}")
                visited.add(vertex)
                
                # Добавляем соседей в обратном порядке
                neighbors = sorted(self.get_neighbors(vertex), reverse=True)
                new_neighbors = []
                for neighbor in neighbors:
                    if neighbor not in visited:
                        stack.append(neighbor)
                        new_neighbors.append(neighbor)
                
                if new_neighbors:
                    print(f"Добавляем соседей в стек: {new_neighbors}")
                else:
                    print("Нет непосещенных соседей")
                
                print(f"Стек: {stack}, Посещенные: {sorted(visited)}")

if __name__ == "__main__":
    # Основная демонстрация
    demonstrate_graph_operations()
    
    # Граф городов
    city_graph = create_city_graph()
    
    # Пошаговая визуализация
    visualizer = GraphVisualizer(directed=False)
    visualizer.add_edge('A', 'B')
    visualizer.add_edge('A', 'C')
    visualizer.add_edge('B', 'D')
    visualizer.add_edge('C', 'D')
    visualizer.add_edge('D', 'E')
    
    print("\n" + "=" * 50)
    print("ПОШАГОВАЯ ВИЗУАЛИЗАЦИЯ ОБХОДА")
    print("=" * 50)
    
    visualizer.print_traversal_step_by_step('A', 'bfs')
    print("\n")
    visualizer.print_traversal_step_by_step('A', 'dfs')
    
    # Сравнение производительности
    performance_comparison()
    
    print("\n" + "=" * 50)
    print("ЛАБОРАТОРНАЯ РАБОТА ВЫПОЛНЕНА")
    print("=" * 50)

4. Тестирован е алгоритмов

def test_graph_algorithms():
    """Тестирование основных алгоритмов работы с графами."""
    
    print("ТЕСТИРОВАНИЕ АЛГОРИТМОВ")
    print("=" * 50)
    
    # Создаем тестовый граф
    test_graph = GraphTraversal(directed=False)
    
    # Граф в виде "дома"
    test_graph.add_edge('A', 'B')
    test_graph.add_edge('A', 'C')
    test_graph.add_edge('B', 'D')
    test_graph.add_edge('C', 'D')
    test_graph.add_edge('D', 'E')
    
    print("Тестовый граф:")
    print(test_graph)
    
    # Тест 1: Проверка обходов
    print("\nТест 1: Сравнение DFS и BFS")
    dfs_result = test_graph.dfs_recursive('A')
    bfs_result = test_graph.bfs('A')
    print(f"DFS из A: {dfs_result}")
    print(f"BFS из A: {bfs_result}")
    
    # Тест 2: Поиск пути
    print("\nТест 2: Поиск пути от A до E")
    path = test_graph.find_path('A', 'E', 'bfs')
    print(f"Путь (BFS): {path}")
    
    # Тест 3: Проверка связности
    print("\nТест 3: Проверка связности")
    components = test_graph.connected_components()
    is_connected = test_graph.is_connected()
    print(f"Компоненты связности: {components}")
    print(f"Граф связный: {is_connected}")
    
    # Тест 4: Добавление изолированной вершины
    print("\nТест 4: Добавление изолированной вершины")
    test_graph.add_vertex('F')
    components = test_graph.connected_components()
    is_connected = test_graph.is_connected()
    print(f"Компоненты после добавления F: {components}")
    print(f"Граф связный: {is_connected}")
    
    # Тест 5: Удаление ребра
    print("\nТест 5: Удаление ребра D-E")
    test_graph.remove_edge('D', 'E')
    components = test_graph.connected_components()
    print(f"Компоненты после удаления D-E: {components}")
    
    return test_graph

# Запуск тестов
if __name__ == "__main__":
    test_graph = test_graph_algorithms()