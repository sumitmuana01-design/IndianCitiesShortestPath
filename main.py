import heapq
import pygame
import sys

pygame.init()

WIDTH, HEIGHT = 800, 600
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 0, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
GRAY = (200, 200, 200)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Indian Cities Shortest Path Finder")

city_graph = {
    'Delhi': {'Chandigarh': 240, 'Jaipur': 280, 'Agra': 200, 'Dehradun': 240},
    'Chandigarh': {'Delhi': 240, 'Shimla': 110, 'Dehradun': 170},
    'Jaipur': {'Delhi': 280, 'Udaipur': 400, 'Ahmedabad': 650},
    'Agra': {'Delhi': 200, 'Lucknow': 300, 'Gwalior': 120},
    'Dehradun': {'Delhi': 240, 'Chandigarh': 170, 'Haridwar': 50},
    'Shimla': {'Chandigarh': 110},
    'Udaipur': {'Jaipur': 400},
    'Ahmedabad': {'Jaipur': 650, 'Mumbai': 530},
    'Lucknow': {'Agra': 300, 'Varanasi': 300},
    'Gwalior': {'Agra': 120},
    'Haridwar': {'Dehradun': 50},
    'Mumbai': {'Ahmedabad': 530, 'Pune': 150},
    'Varanasi': {'Lucknow': 300},
    'Pune': {'Mumbai': 150}
}

city_coords = {
    'Delhi': (400, 250),
    'Chandigarh': (350, 150),
    'Jaipur': (300, 300),
    'Agra': (350, 350),
    'Dehradun': (450, 150),
    'Shimla': (320, 100),
    'Udaipur': (200, 350),
    'Ahmedabad': (150, 400),
    'Lucknow': (450, 350),
    'Gwalior': (320, 380),
    'Haridwar': (480, 180),
    'Mumbai': (100, 450),
    'Varanasi': (520, 380),
    'Pune': (120, 500)
}

def dijkstra_shortest_path(graph, start, end):
    distances = {city: float('inf') for city in graph}
    predecessors = {city: None for city in graph}
    distances[start] = 0
    priority_queue = [(0, start)]
    while priority_queue:
        current_distance, current_city = heapq.heappop(priority_queue)
        if current_city == end:
            break
        if current_distance > distances[current_city]:
            continue
        for neighbor, distance in graph[current_city].items():
            total_distance = current_distance + distance
            if total_distance < distances[neighbor]:
                distances[neighbor] = total_distance
                predecessors[neighbor] = current_city
                heapq.heappush(priority_queue, (total_distance, neighbor))
    path = []
    current = end
    while current is not None:
        path.append(current)
        current = predecessors[current]
    path.reverse()
    return path, distances[end] if distances[end] != float('inf') else None

def draw_map():
    screen.fill(WHITE)
    for city, connections in city_graph.items():
        for connected_city, distance in connections.items():
            start_pos = city_coords[city]
            end_pos = city_coords[connected_city]
            pygame.draw.line(screen, GRAY, start_pos, end_pos, 2)
            mid_x = (start_pos[0] + end_pos[0]) // 2
            mid_y = (start_pos[1] + end_pos[1]) // 2
            dist_text = small_font.render(str(distance), True, BLACK)
            screen.blit(dist_text, (mid_x, mid_y))
    for city, pos in city_coords.items():
        pygame.draw.circle(screen, BLUE, pos, 15)
        city_text = small_font.render(city, True, BLACK)
        screen.blit(city_text, (pos[0] - 20, pos[1] + 20))

def draw_path(path):
    if len(path) < 2:
        return
    for i in range(len(path) - 1):
        start_pos = city_coords[path[i]]
        end_pos = city_coords[path[i + 1]]
        pygame.draw.line(screen, RED, start_pos, end_pos, 4)
    for city in path:
        pos = city_coords[city]
        pygame.draw.circle(screen, RED, pos, 18)
        city_text = small_font.render(city, True, BLACK)
        screen.blit(city_text, (pos[0] - 20, pos[1] + 20))

font = pygame.font.SysFont('Arial', 20)
small_font = pygame.font.SysFont('Arial', 14)
title_font = pygame.font.SysFont('Arial', 24, bold=True)

cities = list(city_graph.keys())
cities.sort()
start_city = "Delhi"
end_city = "Dehradun"
path = []
total_distance = 0
show_result = False

start_dropdown_rect = pygame.Rect(50, 50, 150, 30)
end_dropdown_rect = pygame.Rect(250, 50, 150, 30)
find_path_rect = pygame.Rect(450, 50, 120, 30)

running = True
start_dropdown_open = False
end_dropdown_open = False

while running:
    draw_map()
    if show_result and path:
        draw_path(path)
    pygame.draw.rect(screen, GRAY, start_dropdown_rect)
    pygame.draw.rect(screen, GRAY, end_dropdown_rect)
    pygame.draw.rect(screen, GREEN, find_path_rect)
    start_text = font.render(f"From: {start_city}", True, BLACK)
    end_text = font.render(f"To: {end_city}", True, BLACK)
    find_text = font.render("Find Path", True, BLACK)
    screen.blit(start_text, (start_dropdown_rect.x + 5, start_dropdown_rect.y + 5))
    screen.blit(end_text, (end_dropdown_rect.x + 5, end_dropdown_rect.y + 5))
    screen.blit(find_text, (find_path_rect.x + 20, find_path_rect.y + 5))
    if show_result:
        if path:
            result_text = title_font.render(f"Shortest Path: {' → '.join(path)}", True, RED)
            distance_text = title_font.render(f"Total Distance: {total_distance} km", True, RED)
        else:
            result_text = title_font.render("No path found!", True, RED)
            distance_text = title_font.render("", True, RED)
        screen.blit(result_text, (50, 100))
        screen.blit(distance_text, (50, 130))
    if start_dropdown_open:
        for i, city in enumerate(cities):
            rect = pygame.Rect(start_dropdown_rect.x, start_dropdown_rect.y + (i + 1) * 30, 150, 30)
            pygame.draw.rect(screen, WHITE, rect)
            pygame.draw.rect(screen, BLACK, rect, 1)
            city_text = font.render(city, True, BLACK)
            screen.blit(city_text, (rect.x + 5, rect.y + 5))
    if end_dropdown_open:
        for i, city in enumerate(cities):
            rect = pygame.Rect(end_dropdown_rect.x, end_dropdown_rect.y + (i + 1) * 30, 150, 30)
            pygame.draw.rect(screen, WHITE, rect)
            pygame.draw.rect(screen, BLACK, rect, 1)
            city_text = font.render(city, True, BLACK)
            screen.blit(city_text, (rect.x + 5, rect.y + 5))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            x, y = event.pos
            if start_dropdown_rect.collidepoint(x, y):
                start_dropdown_open = not start_dropdown_open
                end_dropdown_open = False
            elif end_dropdown_rect.collidepoint(x, y):
                end_dropdown_open = not end_dropdown_open
                start_dropdown_open = False
            elif find_path_rect.collidepoint(x, y):
                path, total_distance = dijkstra_shortest_path(city_graph, start_city, end_city)
                show_result = True
            else:
                if start_dropdown_open:
                    for i, city in enumerate(cities):
                        rect = pygame.Rect(start_dropdown_rect.x, start_dropdown_rect.y + (i + 1) * 30, 150, 30)
                        if rect.collidepoint(x, y):
                            start_city = city
                            start_dropdown_open = False
                            show_result = False
                if end_dropdown_open:
                    for i, city in enumerate(cities):
                        rect = pygame.Rect(end_dropdown_rect.x, end_dropdown_rect.y + (i + 1) * 30, 150, 30)
                        if rect.collidepoint(x, y):
                            end_city = city
                            end_dropdown_open = False
                            show_result = False
    pygame.display.flip()

pygame.quit()
sys.exit()
