import pygame
import math
import random
import sys

pygame.init()
WIDTH, HEIGHT = 1320, 780
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("IRON FRONT: World Grand Strategy (No North America)")
clock = pygame.time.Clock()

WATER_COLOR = (22, 38, 58)
GRID_COLOR = (30, 50, 72)
LAND_COLOR = (78, 80, 72)
LAND_BORDER = (55, 57, 52)
PANEL_BG = (28, 33, 41)
PANEL_BORDER = (56, 65, 80)
TEXT_MAIN = (232, 237, 242)
TEXT_DIM = (148, 160, 176)
ACCENT_GOLD = (238, 188, 65)
ACCENT_GREEN = (75, 195, 115)
ACCENT_RED = (220, 72, 78)
ACCENT_BLUE = (75, 155, 235)

font_xs = pygame.font.SysFont("consolas", 12)
font_sm = pygame.font.SysFont("consolas", 14, bold=True)
font_md = pygame.font.SysFont("consolas", 16, bold=True)
font_lg = pygame.font.SysFont("consolas", 21, bold=True)
font_title = pygame.font.SysFont("consolas", 28, bold=True)

MAP_W, MAP_H, MAP_Y = 900, 720, 60
MAP_SCALE = 200
MAP_TOP = math.log(math.tan(math.pi / 4 + math.radians(78) / 2))
JUSTIFY_DAYS = 20
JUSTIFY_COST = 50


def project(lon, lat):
    m = math.log(math.tan(math.pi / 4 + math.radians(lat) / 2))
    return (math.radians(lon + 90) * MAP_SCALE, (MAP_TOP - m) * MAP_SCALE + 4)


COUNTRIES_DATA = [
    {"id": "FRA", "name": "Франция", "color": (52, 98, 180), "pos": (2.5, 46.8), "factories": 4, "pp": 60, "manpower": 1100, "industry": 140,
     "neighbors": ["GER", "ITA", "ESP", "GBR"],
     "polys": [[(-1.8, 43.4), (-1.2, 44.7), (-1.1, 46.2), (-2.2, 47.1), (-4.5, 47.9), (-4.7, 48.5), (-3.0, 48.8), (-1.6, 48.7), (-1.4, 49.7), (0.2, 49.7), (1.6, 50.9), (2.5, 51.1), (4.2, 49.9), (5.8, 49.5), (8.2, 49.0), (7.6, 47.6), (6.0, 46.2), (7.0, 45.9), (7.0, 45.1), (7.6, 43.8), (6.0, 43.1), (4.6, 43.4), (3.1, 43.1), (3.2, 42.4), (0.7, 42.8)],
               [(9.4, 43.0), (9.6, 42.0), (9.2, 41.4), (8.6, 41.9), (8.6, 42.6)]]},
    {"id": "GER", "name": "Германия", "color": (110, 116, 112), "pos": (10.3, 51.0), "factories": 5, "pp": 65, "manpower": 1300, "industry": 160,
     "neighbors": ["FRA", "POL", "ITA", "GBR"],
     "polys": [[(7.2, 53.3), (8.6, 53.9), (8.7, 54.9), (9.9, 54.8), (11.0, 54.0), (12.4, 54.4), (14.2, 53.9), (14.4, 53.3), (14.6, 52.6), (14.9, 51.0), (12.1, 50.3), (13.8, 48.8), (13.0, 47.5), (10.5, 47.5), (7.6, 47.6), (8.2, 49.0), (6.4, 49.5), (6.1, 50.7), (6.0, 51.9), (7.0, 52.2)]]},
    {"id": "POL", "name": "Польша", "color": (190, 70, 95), "pos": (19.3, 52.1), "factories": 3, "pp": 45, "manpower": 900, "industry": 110,
     "neighbors": ["GER", "RUS", "UKR"],
     "polys": [[(14.2, 53.9), (16.5, 54.5), (18.6, 54.8), (19.6, 54.4), (22.8, 54.4), (23.5, 53.9), (23.9, 52.7), (23.2, 52.2), (24.1, 50.8), (22.6, 49.1), (19.0, 49.4), (17.0, 50.3), (14.9, 51.0), (14.6, 52.6), (14.4, 53.3)]]},
    {"id": "GBR", "name": "Британия", "color": (165, 45, 60), "pos": (-1.8, 52.8), "factories": 4, "pp": 60, "manpower": 1000, "industry": 135,
     "neighbors": ["FRA", "GER"],
     "polys": [[(-5.7, 50.1), (-3.0, 50.7), (1.4, 51.2), (1.7, 52.7), (0.3, 53.4), (-0.3, 54.5), (-1.6, 55.6), (-2.6, 56.0), (-1.8, 57.5), (-3.3, 58.6), (-5.0, 58.6), (-6.2, 57.5), (-5.6, 56.3), (-5.0, 55.8), (-4.8, 54.8), (-3.4, 54.9), (-3.0, 53.4), (-4.6, 53.3), (-4.2, 52.3), (-5.2, 51.8), (-3.4, 51.4), (-4.2, 51.2)],
               [(-5.5, 54.3), (-6.1, 55.2), (-7.3, 55.2), (-8.1, 54.5), (-6.3, 54.1)]]},
    {"id": "ESP", "name": "Испания", "color": (205, 150, 50), "pos": (-3.7, 40.2), "factories": 3, "pp": 45, "manpower": 850, "industry": 105,
     "neighbors": ["FRA", "MAR"],
     "polys": [[(-9.3, 43.0), (-7.0, 43.6), (-3.8, 43.5), (-1.8, 43.4), (0.7, 42.8), (3.2, 42.4), (3.1, 41.9), (0.9, 41.0), (-0.3, 39.5), (0.2, 38.8), (-0.7, 37.6), (-2.1, 36.7), (-4.4, 36.7), (-5.6, 36.0), (-6.4, 36.8), (-7.4, 37.2), (-7.0, 38.0), (-7.3, 39.5), (-6.9, 40.0), (-6.8, 41.0), (-6.2, 41.6), (-8.2, 42.1), (-8.9, 42.0)]]},
    {"id": "ITA", "name": "Италия", "color": (60, 150, 85), "pos": (12.8, 42.6), "factories": 3, "pp": 50, "manpower": 950, "industry": 115,
     "neighbors": ["FRA", "GER", "TUR", "EGY"],
     "polys": [[(7.6, 43.8), (8.8, 44.4), (10.2, 43.9), (11.1, 42.4), (12.6, 41.4), (14.0, 40.8), (15.6, 40.0), (16.0, 38.7), (15.7, 37.9), (16.1, 38.0), (16.6, 38.4), (17.1, 39.0), (16.6, 40.1), (16.9, 40.5), (17.9, 40.3), (18.5, 40.1), (18.0, 40.6), (16.9, 41.1), (16.2, 41.9), (14.0, 42.7), (13.6, 43.5), (12.3, 44.8), (12.4, 45.4), (13.7, 45.6), (13.7, 46.5), (12.4, 47.0), (10.5, 46.9), (8.4, 46.4), (7.0, 45.9), (7.0, 45.1)],
               [(12.4, 37.8), (13.4, 38.2), (15.6, 38.3), (15.1, 36.7), (14.3, 37.0)],
               [(8.4, 39.0), (9.6, 39.1), (9.8, 41.0), (8.2, 41.0)]]},
    {"id": "UKR", "name": "Украина", "color": (60, 130, 200), "pos": (31.5, 49.0), "factories": 3, "pp": 45, "manpower": 950, "industry": 110,
     "neighbors": ["POL", "RUS", "TUR"],
     "polys": [[(24.1, 50.8), (23.6, 51.5), (25.0, 51.9), (27.0, 51.6), (30.6, 51.3), (32.0, 52.3), (33.8, 52.4), (35.0, 51.2), (38.2, 50.1), (40.0, 49.6), (40.1, 48.0), (38.3, 47.1), (36.5, 46.7), (35.2, 46.0), (35.4, 45.3), (36.6, 45.4), (35.4, 45.0), (33.6, 44.4), (32.5, 45.4), (33.6, 46.1), (31.5, 46.6), (30.2, 45.8), (29.6, 45.3), (28.2, 45.5), (28.9, 46.5), (27.4, 48.3), (26.6, 48.2), (24.9, 47.7), (22.9, 48.0), (22.1, 48.4), (22.6, 49.1)]]},
    {"id": "RUS", "name": "Россия", "color": (150, 50, 48), "pos": (52.0, 57.0), "factories": 6, "pp": 75, "manpower": 1800, "industry": 190,
     "neighbors": ["POL", "UKR", "KAZ", "CHN", "JPN", "TUR"],
     "polys": [[(30.3, 59.9), (28.7, 60.6), (29.6, 61.2), (31.5, 62.9), (29.6, 64.5), (30.0, 67.7), (28.7, 68.9), (31.0, 69.8), (33.0, 69.3), (36.0, 69.1), (41.0, 67.7), (44.0, 68.4), (53.0, 68.3), (60.0, 68.9), (66.0, 69.5), (69.0, 73.0), (73.0, 71.5), (80.0, 72.5), (87.0, 74.0), (100.0, 76.5), (113.0, 73.5), (120.0, 73.0), (130.0, 71.5), (140.0, 72.5), (150.0, 71.5), (160.0, 70.0), (170.0, 70.0), (180.0, 69.0), (180.0, 65.0), (178.0, 64.7), (172.0, 61.0), (163.5, 58.5), (162.5, 56.0), (156.7, 51.0), (156.0, 57.5), (161.0, 61.5), (155.0, 59.3), (143.0, 59.3), (137.0, 54.0), (141.0, 52.5), (140.5, 48.5), (135.0, 43.5), (130.7, 42.3), (131.2, 44.8), (132.5, 45.0), (134.7, 48.3), (127.5, 49.6), (125.5, 53.0), (120.9, 53.3), (117.4, 49.6), (114.0, 50.2), (108.0, 49.3), (102.0, 51.6), (98.0, 50.3), (90.0, 50.4), (87.3, 49.1), (83.0, 51.0), (80.0, 50.8), (77.0, 53.9), (73.0, 54.0), (70.0, 55.3), (65.0, 54.6), (61.5, 54.0), (61.0, 52.0), (57.5, 50.9), (54.5, 51.0), (50.8, 51.7), (48.0, 50.0), (47.0, 49.0), (46.7, 48.0), (49.0, 46.5), (47.6, 45.6), (47.3, 44.6), (47.6, 43.0), (48.5, 41.8), (46.6, 41.8), (43.5, 42.9), (40.0, 43.4), (38.2, 44.4), (36.7, 45.2), (38.3, 46.4), (38.3, 47.1), (40.1, 48.0), (40.0, 49.6), (38.2, 50.1), (35.0, 51.2), (33.8, 52.4), (32.0, 52.3), (31.5, 53.2), (32.0, 53.8), (30.8, 55.6), (28.2, 56.2), (27.7, 57.5), (27.6, 58.8), (28.0, 59.5)],
               [(142.0, 46.0), (143.5, 49.0), (144.5, 49.0), (143.0, 54.0), (142.0, 54.3), (142.0, 50.0)],
               [(51.5, 71.5), (57.0, 70.6), (62.0, 74.0), (69.0, 76.8), (60.0, 76.3), (55.0, 74.0)]]},
    {"id": "KAZ", "name": "Казахстан", "color": (45, 150, 170), "pos": (67.0, 48.0), "factories": 3, "pp": 50, "manpower": 800, "industry": 115,
     "neighbors": ["RUS", "CHN", "IRN"],
     "polys": [[(87.3, 49.1), (85.7, 48.5), (85.5, 47.1), (82.3, 47.2), (82.5, 45.3), (80.4, 45.0), (80.2, 42.2), (79.2, 42.8), (75.0, 42.8), (74.5, 43.2), (71.0, 42.2), (68.3, 40.8), (66.0, 42.9), (64.5, 43.6), (62.0, 43.5), (61.0, 44.4), (58.5, 45.5), (56.0, 41.3), (52.7, 42.0), (51.3, 44.5), (53.0, 45.3), (53.0, 46.8), (51.3, 47.0), (49.0, 46.5), (46.7, 48.0), (47.0, 49.0), (48.0, 50.0), (50.8, 51.7), (54.5, 51.0), (57.5, 50.9), (61.0, 52.0), (61.5, 54.0), (65.0, 54.6), (70.0, 55.3), (73.0, 54.0), (77.0, 53.9), (80.0, 50.8), (83.0, 51.0)]]},
    {"id": "TUR", "name": "Турция", "color": (185, 55, 60), "pos": (35.0, 39.0), "factories": 3, "pp": 50, "manpower": 1000, "industry": 115,
     "neighbors": ["ITA", "UKR", "RUS", "IRN", "EGY"],
     "polys": [[(26.2, 40.0), (26.6, 41.7), (28.0, 42.0), (29.1, 41.2), (31.3, 41.1), (33.5, 42.0), (35.2, 42.0), (36.6, 41.3), (38.3, 40.9), (41.5, 41.5), (43.4, 41.1), (43.7, 40.1), (44.8, 39.7), (44.0, 39.4), (44.2, 37.3), (42.4, 37.1), (40.8, 37.1), (38.8, 36.7), (36.6, 36.8), (36.2, 36.0), (35.8, 36.7), (34.6, 36.8), (32.6, 36.1), (30.6, 36.7), (29.2, 36.6), (27.4, 37.0), (26.4, 38.3), (26.7, 39.4)]]},
    {"id": "IRN", "name": "Иран", "color": (55, 140, 105), "pos": (54.0, 32.5), "factories": 3, "pp": 50, "manpower": 1050, "industry": 115,
     "neighbors": ["KAZ", "TUR", "IND"],
     "polys": [[(44.8, 39.7), (46.5, 38.9), (48.0, 38.4), (48.9, 38.4), (49.1, 37.6), (50.3, 37.0), (53.9, 36.9), (55.4, 38.0), (57.3, 38.0), (59.5, 37.5), (61.0, 36.6), (61.2, 35.6), (60.7, 34.3), (60.9, 31.5), (61.8, 31.4), (62.8, 29.4), (63.3, 27.2), (61.6, 25.2), (57.3, 25.8), (56.4, 27.2), (54.0, 26.6), (51.5, 27.9), (50.1, 30.2), (48.6, 29.9), (48.0, 30.5), (47.7, 31.4), (46.0, 33.0), (45.4, 34.0), (46.0, 35.7), (45.0, 37.0), (44.2, 37.3), (44.0, 39.4)]]},
    {"id": "CHN", "name": "Китай", "color": (200, 75, 55), "pos": (104.0, 34.0), "factories": 6, "pp": 75, "manpower": 2200, "industry": 200,
     "neighbors": ["RUS", "KAZ", "IND", "JPN"],
     "polys": [[(130.7, 42.3), (131.2, 44.8), (132.5, 45.0), (134.7, 48.3), (127.5, 49.6), (125.5, 53.0), (120.9, 53.3), (117.4, 49.6), (119.9, 46.7), (116.0, 45.5), (112.0, 45.0), (111.0, 43.5), (105.0, 41.6), (97.0, 42.8), (91.0, 45.2), (90.5, 47.5), (87.3, 49.1), (85.7, 48.5), (85.5, 47.1), (82.3, 47.2), (82.5, 45.3), (80.4, 45.0), (80.2, 42.2), (76.0, 40.4), (73.6, 39.5), (74.6, 37.0), (77.8, 35.5), (78.8, 32.5), (79.0, 31.0), (81.0, 30.2), (85.0, 28.3), (88.1, 27.9), (92.0, 27.8), (97.3, 28.2), (98.5, 25.0), (97.5, 23.9), (99.5, 22.0), (101.7, 21.2), (106.0, 22.8), (108.0, 21.6), (110.2, 20.3), (111.0, 21.5), (113.5, 22.2), (117.0, 23.6), (119.5, 25.5), (122.0, 29.9), (121.8, 31.5), (120.5, 33.5), (119.2, 35.0), (120.5, 36.2), (122.5, 37.4), (119.0, 37.2), (117.7, 39.0), (119.5, 40.0), (121.8, 40.9), (121.2, 38.8), (124.3, 39.9), (126.0, 41.4), (128.3, 42.0), (129.7, 42.9)],
               [(108.7, 19.2), (110.0, 20.1), (111.0, 19.6), (109.6, 18.2), (108.7, 18.5)]]},
    {"id": "IND", "name": "Индия", "color": (215, 125, 50), "pos": (78.5, 22.0), "factories": 4, "pp": 60, "manpower": 1900, "industry": 145,
     "neighbors": ["IRN", "CHN", "AUS"],
     "polys": [[(68.2, 23.7), (70.5, 25.0), (70.0, 27.0), (72.5, 28.9), (74.0, 30.5), (74.6, 31.9), (74.5, 32.8), (73.9, 34.5), (75.5, 35.0), (77.8, 35.5), (78.8, 32.5), (79.0, 31.0), (81.0, 30.2), (80.1, 28.8), (84.0, 27.4), (88.1, 26.6), (88.8, 27.3), (92.0, 26.8), (92.0, 27.8), (97.3, 28.2), (96.0, 27.3), (94.6, 25.0), (93.2, 22.5), (92.2, 24.8), (89.9, 25.3), (88.7, 24.2), (89.0, 21.7), (87.0, 21.5), (86.0, 20.0), (84.5, 18.5), (82.3, 16.6), (80.2, 15.5), (80.2, 13.0), (79.8, 10.3), (77.5, 8.1), (76.3, 9.8), (74.9, 12.8), (73.4, 16.5), (72.8, 19.0), (72.6, 21.4), (70.0, 21.0), (69.0, 22.4)]]},
    {"id": "JPN", "name": "Япония", "color": (215, 215, 225), "pos": (138.5, 36.3), "factories": 4, "pp": 60, "manpower": 900, "industry": 150,
     "neighbors": ["CHN", "RUS", "AUS"],
     "polys": [[(130.9, 34.0), (132.0, 35.2), (133.0, 35.5), (135.5, 35.6), (136.8, 37.3), (138.5, 37.4), (140.0, 39.5), (140.0, 41.2), (141.4, 41.4), (142.0, 39.5), (141.0, 37.5), (140.8, 35.8), (139.8, 35.0), (138.8, 34.6), (137.0, 34.6), (135.8, 33.5), (135.1, 34.3), (133.5, 34.4), (132.0, 33.9)],
               [(140.0, 41.4), (140.0, 43.2), (141.6, 45.4), (143.2, 44.2), (145.6, 43.3), (143.3, 42.0), (141.0, 42.5)],
               [(129.7, 33.3), (131.0, 33.9), (131.9, 33.0), (131.3, 31.4), (130.6, 31.0), (130.1, 32.5)],
               [(132.4, 33.0), (132.9, 34.0), (134.5, 34.2), (134.6, 33.8), (133.0, 32.7)]]},
    {"id": "AUS", "name": "Австралия", "color": (55, 120, 180), "pos": (134.0, -25.0), "factories": 3, "pp": 50, "manpower": 750, "industry": 120,
     "neighbors": ["JPN", "IND"],
     "polys": [[(114.1, -21.8), (116.7, -20.6), (121.0, -19.5), (122.3, -17.0), (125.0, -14.6), (127.8, -14.3), (129.6, -15.0), (130.2, -12.4), (132.6, -11.5), (136.0, -12.0), (135.9, -15.0), (139.5, -17.5), (141.6, -15.0), (141.6, -12.6), (142.5, -10.7), (143.5, -14.0), (145.4, -15.0), (146.3, -19.0), (149.0, -21.0), (150.8, -23.5), (153.1, -25.5), (153.6, -28.6), (152.9, -31.5), (151.3, -33.8), (150.0, -37.4), (147.8, -37.9), (146.3, -39.0), (144.0, -38.0), (140.6, -38.0), (139.5, -35.9), (138.0, -35.6), (137.6, -33.0), (136.0, -34.8), (134.0, -32.8), (131.1, -31.5), (126.0, -32.3), (123.6, -33.9), (119.9, -34.0), (118.0, -35.0), (115.0, -34.3), (115.7, -31.6), (114.6, -28.6), (113.4, -26.0)],
               [(144.6, -40.7), (148.3, -40.9), (147.9, -43.2), (146.0, -43.6), (145.0, -42.0)]]},
    {"id": "MAR", "name": "Марокко", "color": (170, 60, 70), "pos": (-6.5, 31.8), "factories": 2, "pp": 40, "manpower": 700, "industry": 85,
     "neighbors": ["ESP", "EGY", "NGA"],
     "polys": [[(-5.9, 35.8), (-2.2, 35.1), (-1.8, 34.6), (-1.2, 32.1), (-3.7, 31.0), (-6.0, 29.6), (-8.7, 28.7), (-8.7, 27.7), (-13.2, 27.7), (-11.5, 28.3), (-9.8, 29.9), (-9.8, 31.4), (-8.5, 33.3), (-6.8, 34.1)]]},
    {"id": "EGY", "name": "Египет", "color": (200, 165, 70), "pos": (29.5, 26.5), "factories": 3, "pp": 50, "manpower": 950, "industry": 105,
     "neighbors": ["ITA", "TUR", "MAR", "NGA", "ZAF"],
     "polys": [[(25.0, 31.6), (29.0, 30.9), (31.0, 31.6), (32.3, 31.3), (34.2, 31.3), (34.9, 29.5), (34.3, 27.8), (32.6, 29.9), (32.9, 28.5), (33.6, 27.2), (35.5, 24.0), (36.9, 22.0), (25.0, 22.0)]]},
    {"id": "NGA", "name": "Нигерия", "color": (55, 140, 80), "pos": (8.0, 9.5), "factories": 2, "pp": 45, "manpower": 1100, "industry": 90,
     "neighbors": ["MAR", "EGY", "ZAF", "BRA"],
     "polys": [[(2.7, 6.4), (4.4, 6.4), (5.6, 5.0), (6.0, 4.3), (7.0, 4.4), (8.5, 4.6), (9.0, 5.9), (11.0, 6.7), (12.3, 8.5), (13.6, 10.2), (14.6, 11.5), (14.2, 13.1), (13.3, 13.6), (10.0, 13.3), (6.0, 13.6), (4.1, 13.5), (3.6, 11.7), (2.8, 9.1)]]},
    {"id": "ZAF", "name": "ЮАР", "color": (60, 120, 170), "pos": (24.5, -29.5), "factories": 3, "pp": 50, "manpower": 850, "industry": 105,
     "neighbors": ["EGY", "NGA"],
     "polys": [[(16.5, -28.6), (20.0, -28.4), (20.0, -24.8), (23.0, -25.3), (25.6, -25.6), (27.0, -23.6), (29.4, -22.1), (31.3, -22.4), (32.0, -25.6), (32.9, -26.9), (32.4, -28.6), (31.0, -29.9), (28.0, -32.7), (25.6, -34.0), (22.0, -34.2), (20.0, -34.8), (18.4, -34.2), (17.9, -32.0)]]},
    {"id": "ARG", "name": "Аргентина", "color": (100, 165, 215), "pos": (-65.0, -36.0), "factories": 3, "pp": 45, "manpower": 800, "industry": 105,
     "neighbors": ["BRA"],
     "polys": [[(-66.2, -21.8), (-62.8, -22.0), (-60.0, -24.0), (-57.6, -25.4), (-55.8, -27.4), (-54.6, -25.6), (-53.8, -27.1), (-55.8, -28.0), (-57.6, -30.2), (-58.2, -33.0), (-58.4, -34.3), (-57.2, -35.3), (-56.7, -36.4), (-57.6, -38.2), (-62.0, -38.9), (-62.3, -40.5), (-65.0, -41.0), (-64.0, -42.3), (-65.5, -45.0), (-67.5, -46.5), (-65.8, -47.8), (-69.0, -50.8), (-68.4, -52.3), (-71.9, -52.0), (-72.3, -50.0), (-71.7, -46.0), (-71.5, -42.0), (-71.2, -37.0), (-70.3, -33.0), (-69.8, -30.0), (-68.5, -27.0), (-68.5, -24.5), (-67.0, -22.8)],
               [(-68.6, -52.6), (-65.1, -54.7), (-68.6, -54.9)]]},
    {"id": "BRA", "name": "Бразилия", "color": (55, 150, 75), "pos": (-50.0, -10.0), "factories": 4, "pp": 55, "manpower": 1200, "industry": 130,
     "neighbors": ["ARG", "NGA"],
     "polys": [[(-66.9, 1.2), (-64.0, 4.0), (-60.7, 5.2), (-56.5, 1.9), (-54.0, 2.2), (-51.6, 4.2), (-50.0, 1.8), (-48.0, -1.0), (-44.5, -2.5), (-41.0, -2.9), (-37.0, -4.8), (-35.2, -5.5), (-35.0, -9.0), (-37.0, -11.0), (-39.0, -13.5), (-39.2, -17.7), (-40.9, -21.9), (-42.0, -23.0), (-44.7, -23.4), (-48.0, -26.0), (-48.6, -28.5), (-50.8, -31.0), (-53.4, -33.7), (-53.1, -32.7), (-55.7, -30.9), (-57.6, -30.2), (-55.8, -28.0), (-53.8, -27.1), (-54.6, -25.6), (-54.3, -24.0), (-55.6, -22.6), (-57.9, -22.1), (-58.0, -20.2), (-57.5, -18.0), (-58.4, -16.3), (-60.2, -15.0), (-60.0, -13.5), (-62.0, -13.0), (-65.3, -10.9), (-68.0, -11.0), (-70.5, -11.0), (-72.4, -10.0), (-73.2, -7.3), (-73.0, -5.0), (-70.0, -4.2), (-69.9, -1.1), (-69.4, 1.1)]]},
]

LAND_DATA = [
    [(-9.0, 36.9), (-9.5, 38.7), (-8.8, 41.0), (-9.3, 43.0), (-7.0, 43.6), (-1.8, 43.4), (-1.2, 46.0), (-2.2, 47.1), (-4.7, 48.5), (-1.6, 48.7), (-1.4, 49.7), (0.2, 49.7), (1.6, 50.9), (2.5, 51.1), (4.0, 51.5), (4.7, 53.0), (7.2, 53.3), (8.6, 53.9), (8.6, 57.1), (10.6, 57.7), (10.5, 56.0), (9.8, 54.9), (11.0, 54.0), (12.4, 54.4), (14.2, 53.9), (18.6, 54.8), (21.1, 55.3), (21.1, 57.0), (23.8, 57.0), (24.4, 58.4), (23.5, 59.2), (28.0, 59.5), (30.3, 59.9), (29.0, 60.3), (25.0, 60.2), (22.5, 60.0), (21.4, 60.9), (21.5, 63.0), (25.4, 65.0), (24.3, 65.8), (22.0, 65.6), (21.0, 64.2), (18.0, 62.5), (17.2, 61.0), (18.7, 60.0), (16.6, 57.5), (16.0, 56.2), (14.2, 55.4), (12.9, 55.5), (12.6, 56.4), (11.0, 58.9), (10.5, 59.4), (8.0, 58.0), (5.6, 58.9), (5.0, 61.0), (6.5, 62.5), (10.0, 64.0), (14.0, 67.0), (16.0, 68.5), (19.0, 70.0), (25.0, 71.1), (28.0, 71.0), (31.0, 69.8), (33.0, 69.3), (36.0, 69.1), (41.0, 67.7), (44.0, 68.4), (53.0, 68.3), (60.0, 68.9), (66.0, 69.5), (69.0, 73.0), (73.0, 71.5), (80.0, 72.5), (87.0, 74.0), (100.0, 76.5), (113.0, 73.5), (120.0, 73.0), (130.0, 71.5), (140.0, 72.5), (150.0, 71.5), (160.0, 70.0), (170.0, 70.0), (180.0, 69.0), (180.0, 65.0), (178.0, 64.7), (172.0, 61.0), (163.5, 58.5), (162.5, 56.0), (156.7, 51.0), (156.0, 57.5), (161.0, 61.5), (155.0, 59.3), (143.0, 59.3), (137.0, 54.0), (141.0, 52.5), (140.5, 48.5), (135.0, 43.5), (130.7, 42.3), (129.8, 41.0), (128.4, 38.6), (129.4, 35.5), (127.0, 34.6), (126.3, 34.6), (126.6, 37.0), (125.2, 37.7), (124.3, 39.9), (121.2, 38.8), (121.8, 40.9), (119.5, 40.0), (117.7, 39.0), (119.0, 37.2), (122.5, 37.4), (120.5, 36.2), (119.2, 35.0), (120.5, 33.5), (121.8, 31.5), (122.0, 29.9), (119.5, 25.5), (117.0, 23.6), (113.5, 22.2), (111.0, 21.5), (110.2, 20.3), (108.0, 21.6), (106.6, 20.0), (105.7, 18.5), (108.8, 15.3), (109.2, 12.0), (106.7, 10.4), (105.0, 8.6), (104.8, 10.5), (103.0, 11.0), (100.9, 13.4), (99.2, 10.0), (100.4, 7.0), (103.4, 4.0), (104.2, 1.4), (101.3, 2.8), (100.3, 5.5), (98.3, 8.0), (98.6, 12.0), (97.6, 16.5), (94.3, 16.0), (94.5, 19.0), (92.3, 20.7), (91.8, 22.3), (90.0, 21.8), (89.0, 21.7), (87.0, 21.5), (86.0, 20.0), (84.5, 18.5), (82.3, 16.6), (80.2, 15.5), (80.2, 13.0), (79.8, 10.3), (77.5, 8.1), (76.3, 9.8), (74.9, 12.8), (73.4, 16.5), (72.8, 19.0), (72.6, 21.4), (70.0, 21.0), (69.0, 22.4), (68.2, 23.7), (66.6, 25.4), (61.6, 25.2), (57.3, 25.8), (56.4, 27.2), (54.0, 26.6), (51.5, 27.9), (50.1, 30.2), (48.6, 29.9), (48.4, 28.5), (50.0, 26.5), (51.6, 24.2), (54.6, 24.2), (56.3, 26.3), (56.4, 24.5), (58.8, 23.5), (59.8, 22.4), (57.8, 19.0), (55.0, 17.0), (52.2, 15.6), (48.7, 14.0), (45.0, 12.8), (43.5, 12.7), (42.8, 15.0), (39.1, 21.5), (37.0, 25.5), (35.0, 28.0), (34.9, 29.5), (34.5, 31.5), (34.9, 32.5), (35.9, 35.0), (36.2, 36.0), (35.8, 36.7), (34.6, 36.8), (32.6, 36.1), (30.6, 36.7), (29.2, 36.6), (27.4, 37.0), (26.4, 38.3), (26.7, 39.4), (26.2, 40.0), (24.0, 40.8), (22.6, 40.6), (23.2, 39.0), (24.0, 38.2), (23.0, 37.5), (22.5, 36.4), (21.7, 36.8), (21.1, 37.8), (21.3, 38.9), (20.0, 39.7), (19.4, 41.0), (19.4, 41.9), (16.0, 43.5), (15.0, 45.0), (13.7, 45.6), (12.4, 45.4), (12.3, 44.8), (13.6, 43.5), (14.0, 42.7), (16.2, 41.9), (16.9, 41.1), (18.0, 40.6), (18.5, 40.1), (17.9, 40.3), (16.9, 40.5), (16.6, 40.1), (17.1, 39.0), (16.6, 38.4), (16.1, 38.0), (15.7, 37.9), (16.0, 38.7), (15.6, 40.0), (14.0, 40.8), (12.6, 41.4), (11.1, 42.4), (10.2, 43.9), (8.8, 44.4), (7.6, 43.8), (6.0, 43.1), (4.6, 43.4), (3.1, 43.1), (3.2, 42.4), (3.1, 41.9), (0.9, 41.0), (-0.3, 39.5), (0.2, 38.8), (-0.7, 37.6), (-2.1, 36.7), (-4.4, 36.7), (-5.6, 36.0), (-6.4, 36.8), (-7.4, 37.2)],
    [(-5.9, 35.8), (-2.2, 35.1), (1.0, 36.5), (3.0, 36.8), (8.6, 36.9), (10.3, 37.3), (11.0, 35.6), (10.1, 34.0), (11.5, 33.1), (15.2, 32.3), (19.0, 30.3), (20.1, 32.4), (23.0, 32.6), (25.0, 31.6), (29.0, 30.9), (31.0, 31.6), (32.3, 31.3), (34.2, 31.3), (34.9, 29.5), (34.3, 27.8), (32.6, 29.9), (32.9, 28.5), (33.6, 27.2), (35.5, 24.0), (36.9, 22.0), (37.4, 18.0), (38.6, 18.0), (39.7, 15.1), (43.3, 12.5), (44.0, 10.4), (51.2, 11.8), (50.9, 10.0), (47.9, 4.4), (42.0, -1.0), (40.0, -3.3), (39.2, -6.8), (40.5, -10.5), (40.6, -15.0), (37.0, -17.6), (35.4, -22.0), (35.5, -24.0), (32.9, -26.0), (32.9, -26.9), (32.4, -28.6), (31.0, -29.9), (28.0, -32.7), (25.6, -34.0), (22.0, -34.2), (20.0, -34.8), (18.4, -34.2), (17.9, -32.0), (16.5, -28.6), (15.2, -27.0), (14.5, -22.9), (11.8, -17.3), (13.6, -12.0), (12.2, -6.0), (9.0, -1.0), (9.3, 1.0), (9.6, 3.0), (8.5, 4.6), (7.0, 4.4), (6.0, 4.3), (5.6, 5.0), (4.4, 6.4), (2.7, 6.4), (-2.0, 4.8), (-7.5, 4.4), (-11.5, 6.9), (-13.3, 9.0), (-15.0, 11.0), (-17.1, 14.7), (-16.5, 19.5), (-17.0, 21.0), (-14.9, 25.0), (-13.2, 27.7), (-11.5, 28.3), (-9.8, 29.9), (-9.8, 31.4), (-8.5, 33.3), (-6.8, 34.1)],
    [(-77.3, 8.6), (-75.5, 10.5), (-72.0, 12.4), (-71.0, 11.0), (-68.5, 10.6), (-64.0, 10.6), (-61.0, 10.0), (-60.0, 8.5), (-57.0, 6.0), (-54.0, 5.7), (-51.6, 4.2), (-50.0, 1.8), (-48.0, -1.0), (-44.5, -2.5), (-41.0, -2.9), (-37.0, -4.8), (-35.2, -5.5), (-35.0, -9.0), (-37.0, -11.0), (-39.0, -13.5), (-39.2, -17.7), (-40.9, -21.9), (-42.0, -23.0), (-44.7, -23.4), (-48.0, -26.0), (-48.6, -28.5), (-50.8, -31.0), (-53.4, -33.7), (-54.9, -34.9), (-56.5, -34.8), (-58.4, -34.3), (-57.2, -35.3), (-56.7, -36.4), (-57.6, -38.2), (-62.0, -38.9), (-62.3, -40.5), (-65.0, -41.0), (-64.0, -42.3), (-65.5, -45.0), (-67.5, -46.5), (-65.8, -47.8), (-69.0, -50.8), (-68.4, -52.3), (-71.0, -53.5), (-74.5, -52.0), (-75.5, -48.0), (-74.0, -44.0), (-73.6, -37.0), (-71.6, -33.0), (-71.3, -29.0), (-70.4, -23.0), (-70.3, -18.3), (-75.0, -15.5), (-76.3, -13.0), (-79.0, -8.0), (-81.3, -4.6), (-80.0, -2.5), (-80.9, -1.0), (-80.0, 1.0), (-78.8, 1.8), (-77.3, 4.0), (-77.5, 7.0)],
    [(49.3, -12.0), (50.5, -15.5), (47.0, -25.0), (45.1, -25.5), (43.3, -22.0), (44.0, -17.0), (46.3, -15.7)],
    [(-6.0, 52.2), (-6.3, 54.1), (-8.1, 54.5), (-8.5, 55.2), (-10.0, 54.2), (-9.9, 51.7), (-8.0, 51.6)],
    [(-22.0, 64.0), (-24.0, 65.5), (-22.0, 66.4), (-16.0, 66.5), (-13.5, 65.2), (-15.0, 64.3), (-18.0, 63.4)],
    [(79.9, 9.8), (81.9, 7.5), (81.0, 6.0), (80.0, 6.2)],
    [(95.3, 5.6), (98.0, 4.0), (104.0, -1.0), (106.0, -3.2), (105.8, -5.8), (102.3, -4.0), (100.4, -1.0), (97.0, 2.5)],
    [(105.2, -6.8), (106.5, -6.0), (111.0, -6.4), (114.6, -7.8), (110.0, -8.1), (106.5, -7.4)],
    [(109.0, 1.5), (111.0, -3.0), (114.5, -4.0), (116.5, -2.0), (117.8, 1.0), (119.0, 5.0), (117.2, 7.0), (115.5, 5.0), (113.0, 3.0), (110.0, 1.9)],
    [(119.5, -5.5), (120.5, 0.5), (124.8, 1.5), (121.0, -1.0), (123.0, -5.0), (120.3, -3.0)],
    [(131.0, -1.0), (135.0, -3.3), (141.0, -2.6), (145.8, -5.0), (147.5, -6.0), (150.5, -10.5), (146.0, -8.5), (143.0, -9.2), (141.0, -9.1), (138.0, -8.4), (137.8, -5.0), (134.0, -4.0), (132.0, -2.8)],
    [(121.0, 25.3), (122.0, 25.0), (120.8, 21.9), (120.1, 23.0)],
    [(120.6, 18.5), (122.3, 18.4), (122.0, 16.0), (124.0, 13.0), (120.6, 14.0), (120.0, 16.2)],
    [(122.0, 7.0), (125.4, 9.8), (126.6, 7.3), (125.4, 5.6), (123.5, 7.7)],
    [(172.7, -34.4), (174.8, -36.8), (178.5, -37.7), (177.0, -39.3), (175.0, -41.5), (174.6, -39.9), (173.8, -39.2)],
    [(172.7, -40.5), (174.3, -41.5), (173.0, -43.8), (171.0, -44.9), (168.5, -46.6), (166.5, -46.0), (168.3, -44.0), (170.8, -42.7)],
]

WATER_DATA = [
    [(28.0, 41.5), (29.1, 41.2), (31.3, 41.1), (33.5, 42.0), (35.2, 42.0), (36.6, 41.3), (38.3, 40.9), (41.5, 41.5), (41.6, 42.6), (40.0, 43.4), (38.2, 44.4), (36.7, 45.2), (36.6, 45.4), (35.4, 45.0), (33.6, 44.4), (32.5, 45.4), (33.6, 46.1), (31.5, 46.6), (30.2, 45.8), (29.6, 45.3), (28.6, 44.0), (27.9, 42.6)],
    [(35.2, 46.0), (36.5, 46.7), (38.3, 47.1), (38.3, 46.4), (36.7, 45.4), (35.4, 45.3)],
    [(49.0, 46.5), (47.6, 45.6), (47.3, 44.6), (47.6, 43.0), (48.5, 41.8), (49.5, 40.2), (48.9, 38.4), (49.1, 37.6), (50.3, 37.0), (53.9, 36.9), (53.0, 39.5), (53.0, 40.6), (52.7, 42.0), (51.3, 44.5), (53.0, 45.3), (53.0, 46.8), (51.3, 47.0)],
]

LAND_W = [[project(*p) for p in poly] for poly in LAND_DATA]
WATER_W = [[project(*p) for p in poly] for poly in WATER_DATA]

countries = {}
divisions = []
div_counter = 1
resources = {}
tech_levels = {}
wars = set()
claims = set()
justifications = {}

player_id = "RUS"
selected_cid = "RUS"
selected_divs = []
ui_counters = []
game_started = False
game_speed = 1
day_timer = 0.0
game_day = 1
combat_effects = []
logs = []

cam_x, cam_y, zoom = 0.0, 0.0, 1.0
dragging = False


def add_log(msg):
    logs.append(f"[Д.{game_day}] {msg}")
    if len(logs) > 6:
        logs.pop(0)


def name(tag):
    return countries[tag]["name"]


def at_war(a, b):
    return frozenset((a, b)) in wars


def is_core_held(a, b):
    return countries[a]["owner"] == b


def has_cause(a, b):
    return (a, b) in claims or is_core_held(a, b)


def can_enter(owner, cid):
    o = countries[cid]["owner"]
    return o == owner or at_war(owner, o)


def declare_war(a, b):
    wars.add(frozenset((a, b)))
    claims.discard((a, b))
    justifications.pop((a, b), None)
    add_log(f"{name(a)} объявила войну: {name(b)}!")


def check_capitulation(tag):
    global selected_divs
    if any(c["owner"] == tag for c in countries.values()):
        return
    divisions[:] = [d for d in divisions if d.owner != tag]
    selected_divs = [d for d in selected_divs if d.owner != tag]
    for w in [w for w in wars if tag in w]:
        wars.discard(w)
    for k in [k for k in claims if tag in k]:
        claims.discard(k)
    for k in [k for k in justifications if tag in k]:
        del justifications[k]
    add_log(f"{name(tag)} капитулировала!")


def to_screen(p):
    return ((p[0] - cam_x) * zoom, MAP_Y + (p[1] - cam_y) * zoom)


def to_world(sx, sy):
    return (sx / zoom + cam_x, (sy - MAP_Y) / zoom + cam_y)


def clamp_cam():
    global cam_x, cam_y
    cam_x = max(0.0, min(MAP_W - MAP_W / zoom, cam_x))
    cam_y = max(0.0, min(MAP_H - MAP_H / zoom, cam_y))


def zoom_at(mx, my, factor):
    global zoom, cam_x, cam_y
    wx, wy = to_world(mx, my)
    zoom = max(1.0, min(8.0, zoom * factor))
    cam_x = wx - mx / zoom
    cam_y = wy - (my - MAP_Y) / zoom
    clamp_cam()


def center_on(wpos, z):
    global zoom, cam_x, cam_y
    zoom = z
    cam_x = wpos[0] - MAP_W / 2 / zoom
    cam_y = wpos[1] - MAP_H / 2 / zoom
    clamp_cam()


class Division:
    def __init__(self, div_id, owner_id, cid, div_type="INF"):
        self.id = div_id
        self.owner = owner_id
        self.cid = cid
        self.div_type = div_type
        self.level = 1
        self.hp = 100.0
        self.max_hp = 100.0
        self.org = 100.0
        self.max_org = 100.0
        self.target_cid = None
        self.move_progress = 0.0
        self.in_combat = False

    def get_stats(self):
        tech = tech_levels[self.owner]
        if self.div_type == "INF":
            atk = (13 + self.level * 4) * (1 + tech["weapons"] * 0.15)
            dfn = (16 + self.level * 5) * (1 + tech["armor"] * 0.15)
            spd = 0.36
        else:
            atk = (25 + self.level * 7) * (1 + tech["weapons"] * 0.15)
            dfn = (21 + self.level * 6) * (1 + tech["armor"] * 0.15)
            spd = 0.56
        return atk, dfn, spd


def spawn_division(owner_id, cid, div_type="INF"):
    global div_counter
    d = Division(div_counter, owner_id, cid, div_type)
    div_counter += 1
    divisions.append(d)
    return d


def init_world():
    global countries, divisions, div_counter, resources, tech_levels, selected_cid, selected_divs, game_day, day_timer, combat_effects, logs
    countries = {}
    divisions = []
    div_counter = 1
    resources = {}
    tech_levels = {}
    combat_effects = []
    logs = []
    wars.clear()
    claims.clear()
    justifications.clear()
    game_day = 1
    day_timer = 0.0
    selected_divs = []

    for c in COUNTRIES_DATA:
        cid = c["id"]
        countries[cid] = {
            "id": cid,
            "name": c["name"],
            "color": c["color"],
            "wpos": project(*c["pos"]),
            "wpolys": [[project(*p) for p in poly] for poly in c["polys"]],
            "owner": cid,
            "factories": c["factories"],
            "neighbors": set(c["neighbors"]),
        }
        resources[cid] = {"pp": c["pp"], "manpower": c["manpower"], "industry": c["industry"]}
        tech_levels[cid] = {"weapons": 0, "armor": 0, "industry": 0}

        spawn_division(cid, cid, "INF")
        if c["factories"] >= 3:
            spawn_division(cid, cid, "INF")
        if c["factories"] >= 4:
            spawn_division(cid, cid, "TANK")

    for cid, c in countries.items():
        for n in c["neighbors"]:
            countries[n]["neighbors"].add(cid)

    selected_cid = player_id


def point_in_poly(x, y, poly):
    inside = False
    n = len(poly)
    p1x, p1y = poly[0]
    for i in range(n + 1):
        p2x, p2y = poly[i % n]
        if y > min(p1y, p2y):
            if y <= max(p1y, p2y):
                if x <= max(p1x, p2x):
                    if p1y != p2y:
                        xinters = (y - p1y) * (p2x - p1x) / (p2y - p1y) + p1x
                    if p1x == p2x or x <= xinters:
                        inside = not inside
        p1x, p1y = p2x, p2y
    return inside


def country_at(mx, my):
    wx, wy = to_world(mx, my)
    for cid, c in countries.items():
        if any(point_in_poly(wx, wy, poly) for poly in c["wpolys"]):
            return cid
    return None


class Button:
    def __init__(self, rect, text, subtext="", color=(48, 56, 70), enabled=True):
        self.rect = pygame.Rect(rect)
        self.text = text
        self.subtext = subtext
        self.color = color
        self.enabled = enabled

    def draw(self, surf):
        mouse_pos = pygame.mouse.get_pos()
        hovered = self.rect.collidepoint(mouse_pos) and self.enabled
        bg = tuple(min(255, c + 22) for c in self.color) if hovered else self.color
        if not self.enabled:
            bg = (34, 38, 45)

        pygame.draw.rect(surf, bg, self.rect, border_radius=6)
        border_col = ACCENT_GOLD if hovered else PANEL_BORDER
        pygame.draw.rect(surf, border_col, self.rect, 2, border_radius=6)

        txt_col = TEXT_MAIN if self.enabled else TEXT_DIM
        if self.subtext:
            t_surf = font_md.render(self.text, True, txt_col)
            s_surf = font_xs.render(self.subtext, True, ACCENT_GOLD if self.enabled else TEXT_DIM)
            surf.blit(t_surf, (self.rect.x + 10, self.rect.y + 6))
            surf.blit(s_surf, (self.rect.x + 10, self.rect.y + 25))
        else:
            t_surf = font_md.render(self.text, True, txt_col)
            surf.blit(t_surf, t_surf.get_rect(center=self.rect.center))

    def is_clicked(self, pos):
        return self.enabled and self.rect.collidepoint(pos)


def update_ai():
    for cid in list(countries.keys()):
        if cid == player_id:
            continue
        owned = [c for c in countries.values() if c["owner"] == cid]
        if not owned:
            continue
        f_divs = [d for d in divisions if d.owner == cid]
        res = resources[cid]

        if game_day >= 12:
            if countries[cid]["owner"] != cid and not at_war(cid, countries[cid]["owner"]):
                declare_war(cid, countries[cid]["owner"])
            for a, b in list(claims):
                if a == cid and random.random() < 0.5:
                    declare_war(a, b)
            busy = any(k[0] == cid for k in justifications)
            war_cnt = sum(1 for w in wars if cid in w)
            if not busy and war_cnt < 2 and res["pp"] >= JUSTIFY_COST and random.random() < 0.06:
                cand = {countries[n]["owner"] for o in owned for n in o["neighbors"]}
                cand = [t for t in cand if t != cid and not at_war(cid, t) and (cid, t) not in claims]
                if cand:
                    target = min(cand, key=lambda t: sum(1 for d in divisions if d.owner == t) + random.random() * 2)
                    res["pp"] -= JUSTIFY_COST
                    justifications[(cid, target)] = JUSTIFY_DAYS
                    if target == player_id:
                        add_log(f"{name(cid)} готовит претензии к вам!")

        if res["industry"] >= 110 and res["manpower"] >= 200 and len(f_divs) < len(owned) * 2 + 1:
            base = random.choice(owned)
            dtype = "TANK" if res["industry"] >= 220 and random.random() < 0.45 else "INF"
            cost_ind = 220 if dtype == "TANK" else 100
            cost_mp = 250 if dtype == "TANK" else 200
            if res["industry"] >= cost_ind and res["manpower"] >= cost_mp:
                res["industry"] -= cost_ind
                res["manpower"] -= cost_mp
                spawn_division(cid, base["id"], dtype)

        if res["pp"] >= 75 + JUSTIFY_COST:
            res["pp"] -= 75
            tech_levels[cid][random.choice(["weapons", "armor", "industry"])] += 1

        for d in f_divs:
            if d.target_cid is None and d.org > 65:
                curr = countries[d.cid]
                enemy_n = [nid for nid in curr["neighbors"] if countries[nid]["owner"] != cid and at_war(cid, countries[nid]["owner"])]
                own_n = [nid for nid in curr["neighbors"] if countries[nid]["owner"] == cid]
                if enemy_n and random.random() < 0.28:
                    d.target_cid = random.choice(enemy_n)
                elif own_n and random.random() < 0.08:
                    d.target_cid = random.choice(own_n)


def update_simulation(dt):
    global day_timer, game_day

    if not game_started or game_speed == 0:
        return

    day_timer += dt * game_speed
    if day_timer >= 1.4:
        day_timer = 0.0
        game_day += 1

        for cid in countries:
            owned = [c for c in countries.values() if c["owner"] == cid]
            total_fac = sum(c["factories"] for c in owned)
            ind_bonus = 1 + tech_levels[cid]["industry"] * 0.2
            resources[cid]["industry"] += int((12 + total_fac * 8) * ind_bonus)
            resources[cid]["pp"] += 3 + len(owned)
            resources[cid]["manpower"] += 30 * len(owned)

        for key in list(justifications):
            justifications[key] -= 1
            if justifications[key] <= 0:
                del justifications[key]
                claims.add(key)
                if key[0] == player_id:
                    add_log(f"Цель войны против {name(key[1])} готова")

        for d in divisions:
            if not d.in_combat and d.target_cid is None:
                d.org = min(d.max_org, d.org + 8)
                d.hp = min(d.max_hp, d.hp + 4)

        if game_day % 2 == 0:
            update_ai()

    for d in list(divisions):
        if d not in divisions:
            continue
        d.in_combat = False
        if d.target_cid is None:
            continue
        if not can_enter(d.owner, d.target_cid):
            d.target_cid = None
            d.move_progress = 0.0
            continue
        target_c = countries[d.target_cid]
        enemies = [ed for ed in divisions if ed.cid == d.target_cid and at_war(ed.owner, d.owner)]

        if enemies:
            d.in_combat = True
            enemy = enemies[0]
            enemy.in_combat = True

            atk_a, dfn_a, _ = d.get_stats()
            atk_b, dfn_b, _ = enemy.get_stats()

            dmg_to_enemy = max(2.2, (atk_a - dfn_b * 0.3)) * dt * game_speed * 1.9
            dmg_to_self = max(1.5, (atk_b - dfn_a * 0.4)) * dt * game_speed * 1.5

            enemy.org -= dmg_to_enemy
            enemy.hp -= dmg_to_enemy * 0.35
            d.org -= dmg_to_self
            d.hp -= dmg_to_self * 0.3

            if random.random() < 0.28:
                p1 = countries[d.cid]["wpos"]
                p2 = target_c["wpos"]
                combat_effects.append([(p1[0] + p2[0]) / 2 + random.uniform(-4, 4), (p1[1] + p2[1]) / 2 + random.uniform(-4, 4), 0.25])

            if enemy.hp <= 0 or enemy.org <= 0:
                if enemy.hp <= 0:
                    divisions.remove(enemy)
                    if d.owner == player_id or enemy.owner == player_id:
                        add_log(f"Уничтожена дивизия ({name(enemy.owner)})")
                else:
                    retreat = [nid for nid in target_c["neighbors"] if countries[nid]["owner"] == enemy.owner]
                    if retreat:
                        enemy.cid = random.choice(retreat)
                        enemy.org = 20
                        enemy.target_cid = None
                    else:
                        divisions.remove(enemy)
            elif d.org <= 0 or d.hp <= 0:
                if d.hp <= 0:
                    divisions.remove(d)
                else:
                    d.target_cid = None
                    d.move_progress = 0.0
                    d.org = 15
        else:
            _, _, spd = d.get_stats()
            d.move_progress += spd * dt * game_speed
            if d.move_progress >= 1.0:
                d.cid = d.target_cid
                d.target_cid = None
                d.move_progress = 0.0
                if target_c["owner"] != d.owner:
                    prev_owner = target_c["owner"]
                    target_c["owner"] = d.owner
                    if d.owner == player_id:
                        add_log(f"Захвачено: {target_c['name']}!")
                    elif prev_owner == player_id:
                        add_log(f"Потеряно: {target_c['name']}!")
                    check_capitulation(prev_owner)


def draw_arrow(start, end, col, w):
    pygame.draw.line(screen, col, start, end, w)
    ang = math.atan2(end[1] - start[1], end[0] - start[0])
    l_pt = (end[0] - 12 * math.cos(ang - 0.45), end[1] - 12 * math.sin(ang - 0.45))
    r_pt = (end[0] - 12 * math.cos(ang + 0.45), end[1] - 12 * math.sin(ang + 0.45))
    pygame.draw.polygon(screen, col, [end, l_pt, r_pt])


def draw_counter(cx, cy, g):
    rect = pygame.Rect(int(cx) - 24, int(cy) - 11, 48, 22)
    sel = any(d in selected_divs for d in g)
    combat = any(d.in_combat for d in g)
    pygame.draw.rect(screen, (10, 12, 14), rect.inflate(4, 4), border_radius=3)

    icon = pygame.Rect(rect.x, rect.y, 22, 16)
    pygame.draw.rect(screen, countries[g[0].owner]["color"], icon)
    sym = pygame.Rect(icon.x + 3, icon.y + 3, 16, 10)
    white = (245, 245, 245)
    pygame.draw.rect(screen, white, sym, 1)
    tanks = sum(1 for d in g if d.div_type == "TANK")
    if tanks:
        pygame.draw.ellipse(screen, white, sym.inflate(-6, -4), 1)
    if tanks < len(g):
        pygame.draw.line(screen, white, sym.topleft, (sym.right - 1, sym.bottom - 1))
        pygame.draw.line(screen, white, (sym.right - 1, sym.top), (sym.left, sym.bottom - 1))

    num = pygame.Rect(rect.x + 22, rect.y, 26, 16)
    pygame.draw.rect(screen, (30, 33, 38), num)
    t = font_sm.render(str(len(g)), True, TEXT_MAIN)
    screen.blit(t, t.get_rect(center=num.center))

    pygame.draw.rect(screen, (18, 20, 22), (rect.x, rect.y + 16, 48, 6))
    org = sum(max(0.0, d.org) for d in g) / (len(g) * 100.0)
    hp = sum(max(0.0, d.hp) for d in g) / (len(g) * 100.0)
    pygame.draw.rect(screen, (70, 200, 90), (rect.x, rect.y + 16, int(48 * org), 3))
    pygame.draw.rect(screen, (220, 180, 60), (rect.x, rect.y + 19, int(48 * hp), 3))

    if sel:
        pygame.draw.rect(screen, ACCENT_GOLD, rect.inflate(4, 4), 2, border_radius=3)
    elif combat:
        pygame.draw.rect(screen, ACCENT_RED, rect.inflate(4, 4), 2, border_radius=3)
    ui_counters.append((rect, g))


def draw_text_shadow(text, font, col, center):
    s = font.render(text, True, (0, 0, 0))
    screen.blit(s, s.get_rect(center=(center[0] + 1, center[1] + 1)))
    s = font.render(text, True, col)
    screen.blit(s, s.get_rect(center=center))


def draw_map():
    screen.set_clip(pygame.Rect(0, MAP_Y, MAP_W, MAP_H))
    screen.fill(WATER_COLOR)

    for lon in range(-90, 181, 15):
        x = to_screen(project(lon, 0))[0]
        pygame.draw.line(screen, GRID_COLOR, (x, MAP_Y), (x, HEIGHT))
    for lat in range(-60, 81, 15):
        y = to_screen(project(0, lat))[1]
        pygame.draw.line(screen, GRID_COLOR, (0, y), (MAP_W, y))

    for poly in LAND_W:
        pts = [to_screen(p) for p in poly]
        pygame.draw.polygon(screen, LAND_COLOR, pts)
        pygame.draw.polygon(screen, LAND_BORDER, pts, 1)
    for poly in WATER_W:
        pygame.draw.polygon(screen, WATER_COLOR, [to_screen(p) for p in poly])

    for c in countries.values():
        fill = countries[c["owner"]]["color"]
        if c["id"] == selected_cid:
            fill = tuple(min(255, ch + 40) for ch in fill)
        edge = tuple(int(ch * 0.45) for ch in countries[c["owner"]]["color"])
        for poly in c["wpolys"]:
            pts = [to_screen(p) for p in poly]
            pygame.draw.polygon(screen, fill, pts)
            pygame.draw.polygon(screen, edge, pts, 1)

    sc = countries[selected_cid]
    for poly in sc["wpolys"]:
        pygame.draw.polygon(screen, ACCENT_GOLD, [to_screen(p) for p in poly], 2)

    for c in countries.values():
        xs = [p[0] for p in c["wpolys"][0]]
        width = (max(xs) - min(xs)) * zoom
        lbl = c["name"] if c["owner"] == c["id"] else f"{c['name']} ({name(c['owner'])})"
        if font_xs.size(lbl)[0] <= width + 10:
            px, py = to_screen(c["wpos"])
            draw_text_shadow(lbl.upper(), font_xs, TEXT_MAIN, (px, py - 20))

    if game_started:
        sp = to_screen(sc["wpos"])
        for nid in sc["neighbors"]:
            pygame.draw.line(screen, (120, 140, 160), sp, to_screen(countries[nid]["wpos"]), 1)

        ui_counters.clear()
        groups = {}
        for d in divisions:
            groups.setdefault((d.cid, d.owner, d.target_cid), []).append(d)

        per_cid = {}
        placed = []
        for (cid, owner, tgt), g in groups.items():
            idx = per_cid.get(cid, 0)
            per_cid[cid] = idx + 1
            bx, by = to_screen(countries[cid]["wpos"])
            by += idx * 25
            if tgt is not None:
                tx, ty = to_screen(countries[tgt]["wpos"])
                attack = countries[tgt]["owner"] != owner
                col = ACCENT_RED if attack else ACCENT_GREEN
                draw_arrow((bx, by), (tx, ty), col, 3 if owner == player_id else 2)
                k = 0.1 if any(d.in_combat for d in g) else 0.1 + 0.4 * max(d.move_progress for d in g)
                bx += (tx - bx) * k
                by += (ty - by) * k
            placed.append((bx, by, g))
        for bx, by, g in placed:
            draw_counter(bx, by, g)

    for eff in list(combat_effects):
        eff[2] -= 0.016
        if eff[2] <= 0:
            combat_effects.remove(eff)
        else:
            ex, ey = to_screen(eff)
            pygame.draw.circle(screen, (255, 205, 70), (int(ex), int(ey)), int(eff[2] * 34))
            pygame.draw.circle(screen, (255, 85, 45), (int(ex), int(ey)), int(eff[2] * 17))

    screen.set_clip(None)


def draw_top_bar():
    pygame.draw.rect(screen, PANEL_BG, (0, 0, WIDTH, 60))
    pygame.draw.line(screen, PANEL_BORDER, (0, 60), (WIDTH, 60), 2)

    if not game_started:
        screen.blit(font_lg.render("ВЫБОР СТРАНЫ — КЛИКНИТЕ НА КАРТЕ ИЛИ В ПАНЕЛИ СПРАВА", True, ACCENT_GOLD), (24, 19))
        return

    p_country = countries[player_id]
    p_res = resources[player_id]
    owned_cnt = sum(1 for c in countries.values() if c["owner"] == player_id)
    total_fac = sum(c["factories"] for c in countries.values() if c["owner"] == player_id)

    screen.blit(font_lg.render(p_country['name'].upper(), True, p_country["color"]), (20, 18))

    info = (
        f"ПВ: {p_res['pp']}  |  "
        f"Пром: {p_res['industry']} (+{total_fac*8}/д)  |  "
        f"Люди: {p_res['manpower']}  |  "
        f"Земли: {owned_cnt}/{len(countries)}"
    )
    screen.blit(font_md.render(info, True, TEXT_MAIN), (250, 21))

    spd_str = "ПАУЗА" if game_speed == 0 else f"{game_speed}x"
    spd_col = ACCENT_RED if game_speed == 0 else ACCENT_GREEN
    screen.blit(font_md.render(f"День: {game_day} [{spd_str}]", True, spd_col), (1120, 21))


def draw_country_select_panel():
    px = 900
    pygame.draw.rect(screen, PANEL_BG, (px, 60, WIDTH - px, HEIGHT - 60))
    pygame.draw.line(screen, PANEL_BORDER, (px, 60), (px, HEIGHT), 2)

    buttons = {}
    y = 74
    screen.blit(font_lg.render("Старт за любую страну", True, ACCENT_GOLD), (px + 15, y))
    y += 26
    screen.blit(font_xs.render("Колесо мыши — зум, СКМ / WASD — двигать карту.", True, TEXT_DIM), (px + 15, y))
    y += 15
    screen.blit(font_xs.render("Войну можно начать только с обоснованной целью.", True, TEXT_DIM), (px + 15, y))
    y += 24

    c = countries[selected_cid]
    r = resources[selected_cid]
    screen.blit(font_md.render(f"Выбрано: {c['name']}", True, c["color"]), (px + 15, y))
    y += 22
    screen.blit(font_sm.render(f"Фабрики: {c['factories']} | Пром: {r['industry']} | Люд: {r['manpower']}", True, TEXT_MAIN), (px + 15, y))
    y += 28

    btn_start = Button((px + 15, y, 390, 44), f"НАЧАТЬ ЗА: {c['name'].upper()}", "ЛКМ по стране на карте или выбор ниже", color=(45, 115, 70))
    btn_start.draw(screen)
    buttons["start_game"] = btn_start
    y += 56

    screen.blit(font_md.render("Быстрый выбор страны:", True, TEXT_MAIN), (px + 15, y))
    y += 24

    for idx, (cid, item) in enumerate(countries.items()):
        bx = px + 15 + (idx % 2) * 200
        by = y + (idx // 2) * 32
        b_col = (68, 78, 96) if cid == selected_cid else (42, 48, 58)
        btn = Button((bx, by, 190, 28), item["name"], color=b_col)
        btn.draw(screen)
        buttons[f"pick_{cid}"] = btn

    return buttons


def draw_game_panel():
    px = 900
    pygame.draw.rect(screen, PANEL_BG, (px, 60, WIDTH - px, HEIGHT - 60))
    pygame.draw.line(screen, PANEL_BORDER, (px, 60), (px, HEIGHT), 2)

    buttons = {}
    y = 72
    p_res = resources[player_id]
    p_tech = tech_levels[player_id]
    prov = countries[selected_cid]
    owner = prov["owner"]

    screen.blit(font_lg.render(f"Регион: {prov['name']}", True, TEXT_MAIN), (px + 15, y))
    y += 26
    screen.blit(font_md.render(f"Владелец: {name(owner)}", True, countries[owner]["color"]), (px + 15, y))
    y += 20
    screen.blit(font_xs.render(f"Фабрики: {prov['factories']} | Дивизий владельца: {sum(1 for d in divisions if d.owner == owner)}", True, TEXT_DIM), (px + 15, y))
    y += 22

    if owner == player_id:
        btn_fac = Button((px + 15, y, 390, 40), "Построить фабрику (+1)", "Цена: 150 Пром.очков", enabled=(p_res["industry"] >= 150))
        btn_fac.draw(screen)
        buttons["build_factory"] = btn_fac
        y += 46
        btn_inf = Button((px + 15, y, 190, 40), "Нанять Пехоту", "100 Пром | 200 Люд.", enabled=(p_res["industry"] >= 100 and p_res["manpower"] >= 200))
        btn_inf.draw(screen)
        buttons["recruit_inf"] = btn_inf
        btn_tnk = Button((px + 215, y, 190, 40), "Нанять Танки", "220 Пром | 250 Люд.", enabled=(p_res["industry"] >= 220 and p_res["manpower"] >= 250))
        btn_tnk.draw(screen)
        buttons["recruit_tnk"] = btn_tnk
        y += 50
    else:
        if at_war(player_id, owner):
            screen.blit(font_md.render("СТАТУС: ИДЁТ ВОЙНА", True, ACCENT_RED), (px + 15, y + 4))
            y += 30
        elif has_cause(player_id, owner):
            reason = "Возврат исконных земель" if is_core_held(player_id, owner) else "Цель войны обоснована"
            btn = Button((px + 15, y, 390, 40), f"Объявить войну: {name(owner)}", reason, color=(130, 40, 45))
            btn.draw(screen)
            buttons["declare_war"] = btn
            y += 46
        elif (player_id, owner) in justifications:
            left = justifications[(player_id, owner)]
            screen.blit(font_sm.render(f"Обоснование цели войны: {left} дн.", True, ACCENT_GOLD), (px + 15, y))
            y += 20
            pygame.draw.rect(screen, (40, 46, 56), (px + 15, y, 390, 10))
            pygame.draw.rect(screen, ACCENT_GOLD, (px + 15, y, int(390 * (JUSTIFY_DAYS - left) / JUSTIFY_DAYS), 10))
            y += 20
        else:
            busy = any(k[0] == player_id for k in justifications)
            sub = "Уже идёт другое обоснование" if busy else f"{JUSTIFY_COST} Полит.власти | {JUSTIFY_DAYS} дней"
            btn = Button((px + 15, y, 390, 40), "Обосновать цель войны", sub, enabled=(p_res["pp"] >= JUSTIFY_COST and not busy))
            btn.draw(screen)
            buttons["justify"] = btn
            y += 46
        y += 4

    pygame.draw.line(screen, PANEL_BORDER, (px + 15, y), (WIDTH - 15, y), 1)
    y += 10
    screen.blit(font_md.render("Дивизии", True, ACCENT_GOLD), (px + 15, y))
    y += 24

    sel = [d for d in selected_divs if d in divisions]
    if sel:
        inf = sum(1 for d in sel if d.div_type == "INF")
        org = sum(d.org for d in sel) / len(sel)
        atk = sum(d.get_stats()[0] for d in sel)
        dfn = sum(d.get_stats()[1] for d in sel)
        screen.blit(font_sm.render(f"{name(sel[0].owner)}: {len(sel)} див. (пех {inf}, танк {len(sel) - inf})", True, TEXT_MAIN), (px + 15, y))
        y += 19
        screen.blit(font_xs.render(f"Атака: {atk:.0f} | Защита: {dfn:.0f} | Орг: {int(org)}%", True, TEXT_DIM), (px + 15, y))
        y += 18
        screen.blit(font_xs.render("ПКМ по соседнему региону — марш / атака", True, ACCENT_GREEN), (px + 15, y))
        y += 22
        if sel[0].owner == player_id:
            cost = sum(d.level * 80 for d in sel)
            btn_up = Button((px + 15, y, 390, 40), "Прокачать выбранные (+1 ур.)", f"Атака и Защита выше | Цена: {cost} Пром.очков", enabled=(p_res["industry"] >= cost))
            btn_up.draw(screen)
            buttons["upgrade_div"] = btn_up
            y += 48
    else:
        screen.blit(font_xs.render("ЛКМ по фишке на карте, Shift — добавить.", True, TEXT_DIM), (px + 15, y))
        y += 28

    pygame.draw.line(screen, PANEL_BORDER, (px + 15, y), (WIDTH - 15, y), 1)
    y += 10
    screen.blit(font_md.render("Технологии Генштаба", True, ACCENT_BLUE), (px + 15, y))
    y += 24

    techs = [
        ("weapons", f"Оружие (Ур.{p_tech['weapons']})", "+15% Атаки всем | 60 Полит.власти"),
        ("armor", f"Броня (Ур.{p_tech['armor']})", "+15% Защиты всем | 60 Полит.власти"),
        ("industry", f"Индустрия (Ур.{p_tech['industry']})", "+20% Пром.очков | 70 Полит.власти"),
    ]
    for key, t_lbl, s_lbl in techs:
        cost = 70 if key == "industry" else 60
        btn = Button((px + 15, y, 390, 38), t_lbl, s_lbl, enabled=(p_res["pp"] >= cost))
        btn.draw(screen)
        buttons[f"tech_{key}"] = btn
        y += 44

    my_wars = [name(next(iter(w - {player_id}))) for w in wars if player_id in w]
    y = HEIGHT - 146
    war_txt = "Войны: " + (", ".join(my_wars) if my_wars else "нет")
    screen.blit(font_xs.render(war_txt[:62], True, ACCENT_RED if my_wars else TEXT_DIM), (px + 15, y))

    y = HEIGHT - 122
    pygame.draw.line(screen, PANEL_BORDER, (px + 15, y), (WIDTH - 15, y), 1)
    y += 6
    for line in logs[-6:]:
        screen.blit(font_xs.render(line, True, TEXT_DIM), (px + 15, y))
        y += 18

    return buttons


def check_victory():
    owners = set(c["owner"] for c in countries.values())
    msg = None
    if player_id not in owners:
        msg, col = "ПОРАЖЕНИЕ! ВАША СТРАНА ПАЛА", ACCENT_RED
    elif len(owners) == 1:
        msg, col = "ПОБЕДА! МИР ПОД ВАШИМ КОНТРОЛЕМ!", ACCENT_GOLD
    if msg:
        overlay = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        screen.blit(overlay, (0, 0))
        txt = font_title.render(msg, True, col)
        screen.blit(txt, txt.get_rect(center=(WIDTH // 2, HEIGHT // 2)))


init_world()
running = True
ui_buttons = {}

while running:
    dt = clock.tick(60) / 1000.0

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN and game_started:
            if event.key == pygame.K_SPACE:
                game_speed = 0 if game_speed > 0 else 1
            elif event.key == pygame.K_1:
                game_speed = 1
            elif event.key == pygame.K_2:
                game_speed = 2
            elif event.key == pygame.K_3:
                game_speed = 4

        if event.type == pygame.MOUSEWHEEL:
            mx, my = pygame.mouse.get_pos()
            if mx < MAP_W and my > MAP_Y:
                zoom_at(mx, my, 1.15 ** event.y)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 2:
            dragging = False

        if event.type == pygame.MOUSEMOTION and dragging:
            cam_x -= event.rel[0] / zoom
            cam_y -= event.rel[1] / zoom
            clamp_cam()

        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = event.pos
            on_map = mx < MAP_W and my > MAP_Y

            if event.button == 2 and on_map:
                dragging = True

            elif not game_started:
                if event.button == 1 and on_map:
                    cid = country_at(mx, my)
                    if cid:
                        selected_cid = player_id = cid
                elif event.button == 1 and mx >= MAP_W:
                    if "start_game" in ui_buttons and ui_buttons["start_game"].is_clicked((mx, my)):
                        player_id = selected_cid
                        game_started = True
                        center_on(countries[player_id]["wpos"], 2.5)
                        add_log(f"Вы возглавили: {name(player_id)}!")
                    else:
                        for cid in countries:
                            key = f"pick_{cid}"
                            if key in ui_buttons and ui_buttons[key].is_clicked((mx, my)):
                                selected_cid = player_id = cid
                                break
            elif event.button == 1:
                if on_map:
                    hit = next((g for rect, g in reversed(ui_counters) if rect.collidepoint((mx, my))), None)
                    if hit:
                        if pygame.key.get_mods() & pygame.KMOD_SHIFT and selected_divs and selected_divs[0].owner == hit[0].owner:
                            selected_divs = selected_divs + [d for d in hit if d not in selected_divs]
                        else:
                            selected_divs = list(hit)
                        selected_cid = hit[0].cid
                    else:
                        cid = country_at(mx, my)
                        if cid:
                            selected_cid = cid
                        selected_divs = []
                elif mx >= MAP_W:
                    p_res = resources[player_id]
                    prov = countries[selected_cid]

                    if "build_factory" in ui_buttons and ui_buttons["build_factory"].is_clicked((mx, my)):
                        p_res["industry"] -= 150
                        prov["factories"] += 1
                        add_log(f"Фабрика построена: {prov['name']}")

                    elif "recruit_inf" in ui_buttons and ui_buttons["recruit_inf"].is_clicked((mx, my)):
                        p_res["industry"] -= 100
                        p_res["manpower"] -= 200
                        nd = spawn_division(player_id, selected_cid, "INF")
                        selected_divs = [nd]
                        add_log(f"Пехота #{nd.id} сформирована")

                    elif "recruit_tnk" in ui_buttons and ui_buttons["recruit_tnk"].is_clicked((mx, my)):
                        p_res["industry"] -= 220
                        p_res["manpower"] -= 250
                        nd = spawn_division(player_id, selected_cid, "TANK")
                        selected_divs = [nd]
                        add_log(f"Танки #{nd.id} сформированы")

                    elif "justify" in ui_buttons and ui_buttons["justify"].is_clicked((mx, my)):
                        p_res["pp"] -= JUSTIFY_COST
                        justifications[(player_id, prov["owner"])] = JUSTIFY_DAYS
                        add_log(f"Начато обоснование против {name(prov['owner'])}")

                    elif "declare_war" in ui_buttons and ui_buttons["declare_war"].is_clicked((mx, my)):
                        declare_war(player_id, prov["owner"])

                    elif "upgrade_div" in ui_buttons and ui_buttons["upgrade_div"].is_clicked((mx, my)):
                        for d in selected_divs:
                            if d in divisions and d.owner == player_id:
                                p_res["industry"] -= d.level * 80
                                d.level += 1
                        add_log(f"Прокачано дивизий: {len(selected_divs)}")

                    elif "tech_weapons" in ui_buttons and ui_buttons["tech_weapons"].is_clicked((mx, my)):
                        p_res["pp"] -= 60
                        tech_levels[player_id]["weapons"] += 1
                        add_log("Технология оружия улучшена!")

                    elif "tech_armor" in ui_buttons and ui_buttons["tech_armor"].is_clicked((mx, my)):
                        p_res["pp"] -= 60
                        tech_levels[player_id]["armor"] += 1
                        add_log("Технология брони улучшена!")

                    elif "tech_industry" in ui_buttons and ui_buttons["tech_industry"].is_clicked((mx, my)):
                        p_res["pp"] -= 70
                        tech_levels[player_id]["industry"] += 1
                        add_log("Индустрия прокачана!")

            elif event.button == 3 and on_map:
                cid = country_at(mx, my)
                mine = [d for d in selected_divs if d in divisions and d.owner == player_id]
                if cid and mine:
                    msg = None
                    for d in mine:
                        if cid == d.cid:
                            d.target_cid = None
                            d.move_progress = 0.0
                        elif cid not in countries[d.cid]["neighbors"]:
                            msg = "Движение только в соседние регионы!"
                        elif not can_enter(player_id, cid):
                            msg = f"Нет войны с {name(countries[cid]['owner'])} — нужна цель войны"
                        else:
                            d.target_cid = cid
                            d.move_progress = 0.0
                            msg = msg or f"{len(mine)} див. -> {countries[cid]['name']}"
                    if msg:
                        add_log(msg)

    keys = pygame.key.get_pressed()
    pan = 500 * dt / zoom
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        cam_x -= pan
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        cam_x += pan
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        cam_y -= pan
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        cam_y += pan
    clamp_cam()

    update_simulation(dt)

    screen.fill(PANEL_BG)
    draw_map()
    draw_top_bar()
    if not game_started:
        ui_buttons = draw_country_select_panel()
    else:
        ui_buttons = draw_game_panel()
        check_victory()

    pygame.display.flip()

pygame.quit()
sys.exit()
