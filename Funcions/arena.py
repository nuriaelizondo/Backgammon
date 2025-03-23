from board import Board, Move, DiceCup
from dataclasses import dataclass
from random import randint
import pickle
import human_vs_human

@dataclass
class User:
    id: int
    username: str
    wins: int
    games: int

class Game:
    _id: int
    _seed: int
    _players: tuple[User,User]
    _board: Board
    _moves: list[Move] = []

    def __init__(self, id: int, player1: User, player2: User, seed: int|None = None, board: Board|None = None, moves: list[Move]|None = None) -> None:
        """Constructor de la classe Game. Per crear un nou joc desde zero només cal un identificador i dos jugadors. 
        La resta de paràmetres són per crear jocs ja començats. """

        self._id, self._players = id, (player1, player2)
        self._seed = seed if seed is not None else generate_seed()
        self._moves = moves if moves is not None else []
        
        cup = DiceCup(self._seed)
        self._board = board if board is not None else Board(cup.roll())

def generate_seed() -> int:
    return randint(1000, 100000)
        
class Arena:
    _users: dict[str, User]        # Guardar als REGISTRATS usuaris amb el seu nom com a clau
    _users_id: dict[int, str]      # Veure el nom d'un usuari mitjançant el seu identificador
    _in: dict[str, User]           # Usuaris dins de l'aplicació
    _games: dict[int, Game]

    def __init__(self, )

    def register(self, username: str) -> None:
        """Registrar un nou usuari, tot donant-li un identificador únic."""
        if username in self._users:       # No repetir noms d'usuari
            raise ValueError("")
        
        id = randint(100000, 999999)
        while id in self._users_id:       # Assegurar que no repetim identificador
            id = randint(100000, 999999)

        user = User(id, username, 0, 0)
        self._users[username] = user
        self._users_id[id] = username

        print("User", username, "has been registered successfully.")
    
    def unregister(self, user: User) -> None:
        """Dona de baixa un usuari. Si l'usuari no estava registrat no dona error."""
        del self._users[user.username]
        del self._users_id[user.id]

    def login(self, name: str) -> None:
        """Permet a un usuari entrar a l'aplicació mitjançant el seu nom."""
        try:
            self._in[name] = self._users[name]
        except:
            raise ValueError("Usuari no resgistrat o nom d'usuari incorrecte.")
        
        print("User", name, "has logged in successfully.")
     
    def logout(self, username: str) -> None:
        """Permet a un usuari sortir de l'aplicació mitjançant el seu nom. ´
        Si no havia iniciat sessió no dona error."""
        del self._in[username]

        print("User", username, "has logged out successfully.")

    def registered_users(self) -> list[User]:
        """Retorna una llista de tots els usuaris registrats."""

        return list(self._users.values())
        
    def connected_users(self) -> list[User]:
        """Retorna una llista de tots els usuaris connectats."""

        return list(self._in.values())

    def user_by_name(self, username: str) -> User|None:
        """Buscar usuaris pel seu nom. Retorna None si l'usuari no existeix."""

        return self._users.get(username, None)

    def user_by_id(self, id: int) -> User|None:
        """Buscar un usuari pel seu identificador. Retorna None si l'usuari no existeix."""
        name = self._users_id.get(id, None)
        if name == None:
            return name
        else:
            return self._users[name]
        
    def new_game(self, user1: User, user2: User) -> Game:
        """Crear una nova partida entre dos usuaris."""
        id = randint(100000,999999)
        while id in self._games:            # Assegurar que no repetim identificador.
            id = randint(100000,999999)
        
        return Game(id, user1, user2)

    def play(self, game: Game) -> None:
        """Permetre als usuaris realitzar una partida."""

    # Obtenir la llista de totes les partides d'un usuari.

    # Obtenir una partida en particular d'un usuari. si és acabada cal retornar llavor del gobelet.

    def classification(self) -> list[User]:
        """Classificació dels usuaris, ordenats per percentatge de partides guanyades."""
    # Classificació dels usuaris, ordenats perpercentatge de partides guanyades.