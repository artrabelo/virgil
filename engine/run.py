from engine.database import Database
from engine.player import Player
from engine.core import Game
from engine.dummy import *
from datetime import datetime
from .file_handler import load_data, write_data
import logging
import argparse
import sys
import os
import json

logging.basicConfig(
    level=logging.DEBUG,
    #filename=f"logs/{datetime.strftime(datetime.now(), '%Y%m%d-%H%M%S')}.log",
    #filemode="w",
    encoding="utf-8",
    format="[%(asctime)s] %(levelname)s - %(message)s",
    datefmt="%d/%m/%Y %H:%M:%S")

# Inicializa as variáveis
ROOT = os.path.abspath(os.path.curdir)
LOGS = os.path.join(ROOT, "logs")
os.makedirs(LOGS, exist_ok=True)
PROJECTS_PATH = os.path.join(ROOT, "projects")


def build_parser():
    parser = argparse.ArgumentParser(
        prog="virgil",
        description="Uma engine simples para criação de jogos no estilo texto-aventura")
    parser.add_argument("help", action="store_true", help="Mostra esta mensagem de ajuda")
    subparsers = parser.add_subparsers(dest="command")

    load_parser = subparsers.add_parser("load", help="Carrega um projeto existente")
    load_parser.add_argument("path", help="Caminho do projeto")

    new_parser = subparsers.add_parser("new", help="Cria um novo projeto")
    new_parser.add_argument("title", help="Título do novo projeto.")

    return parser


def is_valid_project(project_path):
    data_path = os.path.join(project_path, "data")
    logging.debug(f"Data path: {data_path} ({os.path.isdir(data_path)})")
    config_path = os.path.join(project_path, "config.json")
    logging.debug(f"Config path: {config_path} ({os.path.isfile(config_path)})")
    return os.path.isdir(data_path) and os.path.isfile(config_path)


def create_new_project(project_name):
    project_path = os.path.join(PROJECTS_PATH, project_name)
    logging.debug(f"Caminho do projeto: {project_path}")

    if os.path.exists(project_path):
        raise FileExistsError("Projeto já existe.")

    os.makedirs(os.path.join(project_path, "data", "maps"))
    write_data(os.path.join(project_path, "config.json"), DUMMY_CONFIG)
    write_data(os.path.join(project_path, "data", "player.json"), DUMMY_PLAYER)
    write_data(os.path.join(project_path, "data", "items.json"), DUMMY_ITEMS)
    write_data(os.path.join(project_path, "data", "statuses.json"), DUMMY_STATUSES)
    write_data(os.path.join(project_path, "data", "maps", "example_map.json"), DUMMY_MAP)

    return project_path


def load_project(project_path):
    if not os.path.isdir(project_path):
        raise FileNotFoundError("Diretório não encontrado.")
    if not is_valid_project(project_path):
        raise ValueError("Diretório não contém um projeto válido.")
    return os.path.abspath(project_path)


def main(PROJECT_PATH):

    # Get data from project path
    data_path = os.path.join(PROJECT_PATH, "data")
    # Load config.json from project path
    config_path = load_data(os.path.join(PROJECT_PATH, "config.json"))

    db = Database(root=data_path)
    player = Player()

    game = Game(db, player, config=config_path)
    game.enter_location(player.y, player.x, explicit_call=True)

    while not game.is_player_dead and not game.exit_request:
        if game.stats:
            game.update_player_status()
        try:
            game.command_parser()
        except KeyboardInterrupt:
            print(f"Use '(q)uit' para sair do jogo.")


if __name__ == "__main__":

    parser = build_parser()
    args = parser.parse_args()

    if args.command == "load":
        project = load_project(args.path)
    elif args.command == "new":
        logging.debug(f"Criando novo projeto: '{args.title}'")
        project = create_new_project(args.title)
    else:
        print("Nenhum projeto foi carregado.")

    if project:
        main(project)
