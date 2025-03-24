from board import Board, Move, DiceCup, WHITE, OptionalPlayer
import human_vs_human
from show import show
from dataclasses import dataclass
from random import randint
import pickle


class RegistrationError(Exception):
    """"""
class GameError(Exception):
    """"""

@dataclass
class User:
    id: int
    username: str
    wins: int
    num_games: int
    games: list['Game']

    def ended_last_game(self) -> bool:
        """Retorna si l'última partida jugada està acabada o no. Si encara no ha jugat partides retorna True."""
        if not self.games:
            return True
        return self.games[-1].end

@dataclass
class Game:
    id: int
    seed: int
    cup: DiceCup
    players: tuple[User,User]
    board: Board
    moves: list[Move]
    end: bool = False

def generate_seed() -> int:
    return randint(1000, 100000)
        
class Arena:
    _users: dict[str, User]        # Guardar als REGISTRATS usuaris amb el seu nom com a clau
    _users_id: dict[int, str]      # Veure el nom d'un usuari mitjançant el seu identificador
    _in: dict[str, User]           # Usuaris dins de l'aplicació
    _current_games: dict[int, Game]

    def __init__(self, )
        """Contructor de la classe Arena."""

    def register(self, username: str) -> None:
        """Registrar un nou usuari, tot donant-li un identificador únic."""
        if username in self._users:       # No repetir noms d'usuari
            raise ValueError("")
        
        id = randint(100000, 999999)
        while id in self._users_id:       # Assegurar que no repetim identificador
            id = randint(100000, 999999)

        user = User(id, username, 0, 0, [])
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
        """Crear una nova partida entre dos usuaris. Un usuari no pot jugar contra ell mateix,
        els dos usuaris han d'estar connectats i no poden jugar una partida si ja tenen una començada."""

        if user1.username == user2.username: # No pots jugar contra tu mateix
            raise GameError("No pots jugar contra tu mateix!")####
        if user1.username not in self._in or user2.username not in self._in:
            raise GameError("Cal que els dos usuaris estiguin connectats!")####
        if not(user1.ended_last_game() and user2.ended_last_game()):
            raise GameError("No pots jugar dues partides alhora!")####

        id = randint(100000,999999)
        while id in self._current_games:            # Assegurar que no repetim identificador.
            id = randint(100000,999999)
        
        seed = generate_seed()
        cup = DiceCup(seed)

        game = Game(id, seed, cup, (user1, user2), Board(cup.roll()), [])
        user1.games.append(game)
        user2.games.append(game)
        self._current_games[id] = game

        return game

    def play(self, game: Game) -> None:
        """Permetre als usuaris realitzar una partida. Precondició: el joc s'ha d'haver creat mitjançant
        la funció new_game. El user1 és el blanc i el user2 és el negre sempre."""
        user1, user2 = game.players[0], game.players[1]
        print(f'{user1.username} és el jugador blanc i {user2.username} és el jugador negre')

        board = game.board
        show(board)
        while not board.over():
            print("White move?") ###############################################33
            move = human_vs_human.read_move(board)
            game.moves.append(move)
            board = board.play(move)
            board = board.next(game.cup.roll())
            show(board)

            if not board.over():
                print("Black move?")
                board = board.flip()
                move = human_vs_human.read_move(board)
                game.moves.append(move)
                board = board.play(move)
                board = board.flip()
                board = board.next(game.cup.roll())
                show(board)

        print(f"Winner: {'W' if board.winner() == WHITE else 'B'}")
        print(f"Seed: {game.seed}")

        self._update_games(board.winner(), user1, user2)
        del self._current_games[game.id]

    def _update_games(self, winner: OptionalPlayer, user1: User, user2: User) -> None:
        """Actualitza el nombre de partides guanyades i jugades de dos usuaris donats. 
        Prec: user1 és el que ha jugat amb les blanques, user2 amb les negres."""
        if winner == WHITE:
            user1.wins += 1
        else:
            user2.wins += 1
        
        user1.num_games += 1
        user2.num_games += 1

    def games(self, user: User) -> list[Game]:
        "Obtenir la llista de totes les partides d'un usuari."
        return user.games

    def find_game(self, user: User, id_game: int) -> Game|int:
        """Obtenir una partida en particular d'un usuari. Si és acabada cal retornar llavor del gobelet."""
        if not user.username in self._users:
            raise LookupError("Jugador no registrat!")

        for game in user.games:
            if game.id == id_game:
                if game.end:
                    return game.seed
                else:
                    return game
                
        raise LookupError("Joc no trobat!")

    def classification(self) -> list[User]:
        """Classificació dels usuaris, ordenats per percentatge de partides guanyades."""
        users = list(self._users.values())
        users.sort(key=lambda user: - user.wins / user.num_games if user.num_games > 0 else 0)
        return users
    
