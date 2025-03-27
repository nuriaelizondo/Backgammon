from __future__ import annotations
from dataclasses import dataclass
from typing import Literal


WHITE = 0
BLACK = 1
BAR = -1


type Player = Literal[0] | Literal[1]
type OptionalPlayer = Player | None


@dataclass
class Dice:

    die1: int  # 1..6
    die2: int  # 1..6

    def copy(self) -> Dice:
        return Dice(self.die1, self.die2)

    def is_double(self) -> bool:
        return self.die1 == self.die2

    def is_valid(self) -> bool:

        return 1 <= self.die1 <= 6 and 1 <= self.die2 <= 6


class DiceCup:

    _a = 1664525
    _c = 1013904223
    _m = 2**32
    _seed: int

    def __init__(self, seed: int):
        self._seed = seed

    def roll(self) -> Dice:
        return Dice((self._next() % 1009)% 6 + 1, (self._next()% 1009) % 6 + 1)

    def _next(self) -> int:
        self._seed = (self._a * self._seed + self._c) % self._m
        return self._seed


@dataclass
class Jump:

    point: int  # 0..23 | -1 (bar)
    pips: int  # 1..6


@dataclass
class Move:

    jumps: list[Jump]  # length 0-4


class Board:
    _dice: Dice
    _turn: int
    _cells:list[int]
    _barW: int
    _barB: int

    def __init__(self, dice: Dice, turn: int = 1, cells: list[int] | None = None, barW: int = 0, barB: int = 0) -> None:
        """Constructor de la classe board. Per crear un tauler des de zero només calen com a paràmetre d'entrada els daus."""

        self._dice, self._turn = dice.copy(), turn
        self._barW, self._barB = barW, barB
        if cells is None:
            self._cells = [2, 0, 0, 0, 0, -5, 0, -3, 0, 0, 0, 5, -5, 0, 0, 0, 3, 0, 5, 0, 0, 0, 0, -2]
        else:
            self._cells = cells[:]

    def copy(self) -> Board:
        """Retorna una còpia d'un tauler donat."""
        return Board(self._dice.copy(), self._turn, self._cells[:], self._barW, self._barB)

    def flip(self) -> Board:
        """Gira les caselles del tauler per a què sigui més fàcil treballar amb les fitxes negres.
        Una vegada girat, totes les altres funcions del mòdul es poden aplicar per al jugador negre."""
        cells = self.cells()
        cells_invertit = [-cells[i] for i in range(23, -1, -1)]
        return Board(self._dice.copy(), self._turn, cells_invertit[:], self._barW, self._barB)

    def cells(self) -> list[int]:
        """Retorna una llista de l'estat actual de les caselles en el tauler."""
        return self._cells[:]

    def cell(self, i: int) -> int:
        """Retorna les fitxes que hi ha a la casella i del tauler. Si és un número positiu 
        són fitxes blanques, si és negatiu negres i si és zero vol dir que la casella està buida."""
        return self._cells[i]

    def bar(self, player: Player) -> int:
        """Retorna quantes fitxes té a la barra un jugador donat."""
        if player == WHITE:
            return self._barW
        else:
            return self._barB

    def off(self, player: Player) -> int:
        """Retorna quantes fitxes ja ha tret un jugador."""
        white_checkers = 0      # Variable per indicar les fitxes que té actualment el jugador blanc al tauler
        for cell in self._cells:
            if cell > 0:
                white_checkers += cell
        if player == WHITE:
            return 15 - white_checkers - self._barW
        else:
            return 15 + sum(self._cells) - white_checkers - self._barB   # Retorna les que estan fora negres

    def dice(self) -> Dice:
        """Retorna una còpia dels daus del tauler."""
        return self._dice.copy()

    def turn(self) -> int:
        """Retorna 0 si és el torn del jugador que va amb les blanques o retorna 1 si li toca al de les negres."""
        return self._turn

    def current(self) -> OptionalPlayer:
        """Retorna quin de qui és el torn actual, qui està jugant."""
        if self.over():
            return None
        elif self.turn() % 2 == 1:
            return WHITE
        else:
            return BLACK

    def winner(self) -> OptionalPlayer:
        """Retorna quin jugador és el guanyador de la partida, si encara no ha guanyat cap dels dos retorna None."""
        if self.off(WHITE) == 15:
            return WHITE
        elif self.off(BLACK) == 15:
            return BLACK
        return None

    def over(self) -> bool:
        """Retorna si la partida ha acabat o no."""
        return self.off(WHITE) == 15 or self.off(BLACK) == 15
    
    def valid_moves(self) -> list[Move]:
        """Retorna una llista amb tots els moviments vàlids del tauler actual."""
        if self.dice().is_double():
            return self._valid_moves_double()
        else:
            return self._valid_moves_not_double()
         
    def is_valid_move(self, move: Move) -> bool:
        """Retorna si un moviment és vàlid en un tauler donat."""
        v_moves = self.valid_moves()
        if not v_moves and move.jumps == []:
            return True
        return move in v_moves
        
    def play(self, move: Move) -> Board:
        """Retorna el tauler resultant d'aplicar un moviment al tauler actual. Prec: el moviment ha de ser legal."""

        player = self.current()
        assert player is not None
        cells = self.cells()
        bar_current, bar_oponent = self.bar(player), self.bar(self._opponent(player))

        for jump in move.jumps:
            new_position = jump.point + jump.pips
            if jump.point == -1:
                bar_current -= 1
            else:
                cells[jump.point] -= 1
            
            if new_position < 24:
                if cells[new_position] < 0: # Hi ha una fitxa del jugador contrari (tenim la garantia que com a molt hi ha una per la prec. de que són moviments legals)
                    bar_oponent += 1
                    cells[new_position] += 1 # Per posar-ho a zero
                cells[new_position] += 1

        if player == BLACK:
            bar_current, bar_oponent = bar_oponent, bar_current
        return Board(self.dice(), self.turn(), cells, bar_current, bar_oponent)

    def next(self, dice: Dice) -> Board:
        """Retorna el tauler amb els daus i jugador següents."""
        return Board(dice.copy(), self._turn + 1, self.cells(), self._barW, self._barB)
    
    def _validate(self, move: Move) -> bool:
        """Valida que un moviment és legal. No té en compte si es fan el màxim de moviments possibles."""
        player = self.current()
        assert player is not None
        bar, cells = self.bar(player), self.cells()

        for jump in move.jumps:
            new_position = jump.point + jump.pips

            if bar > 0:
                if jump.point != -1:
                    return False
            else:
                if jump.point == -1:
                    return False
                elif jump.point > 23:
                    return False
                if not cells[jump.point] > 0:
                    return False
            
            if new_position > 23:
                if not self._can_bear_off(cells):
                    return False
                else:
                    if new_position > 24:
                        for i in range(18, jump.point): # Si té fitxes a casa més a l'esquerra ha de tirar aquelles.
                            if cells[i] > 0:
                                return False
            else:
                if self._occupied(new_position):
                    return False
                if self.cell(new_position) == -1: # Hi ha una fitxa de l'adversari
                    cells[new_position] = 0
                
            if jump.point == -1:        # Actualitzar la fitxa que has mogut
                bar -= 1
            else:
                cells[jump.point] -= 1

            if 0 <=  new_position < 24:     # Actualitzar a on cau la fitxa:
                cells[new_position] += 1

        return True

    def _add_if_valid(self, move: Move, moves: list[Move]) -> None:
        """Afegeix un moviment a la llista moves si aquest moviment és vàlid."""
        if self._validate(move):
            moves.append(move)

    def _can_bear_off(self, cells: list[int]) -> bool:
        """Retorna si es poden treure fitxes del tauler (bear off). 
        És a dir, retorna si totes les fitxes del jugador estan a 'casa'."""
        player = self.current()
        assert player is not None
        if self.bar(player) != 0:  
            return False
        for i in range(18):
            if cells[i] > 0:
                return False
            
        return True
    
    def _occupied(self, i: int) -> bool:
        """Retorna si la casella i està ocupada per dos o més fitxes contràries."""
        if self.cell(i) < -1:
            return True
        return False
    
    def _opponent(self, player: Player) -> Player:
        """Retorna el jugador contrari a un jugador donat."""
        if player == WHITE:
            return BLACK
        return WHITE
    
    def _valid_moves_not_double(self) -> list[Move]:
        """Retorna una llista amb tots els moviments vàlids del tauler actual si el dau NO és doble. 
        En el cas que el dau sigui doble, cal cridar a valid_moves_if_double()."""
        dice = self.dice()
        moves: list[Move] = []

        """Provar totes les combinacions possibles amb dos daus, començant primer per un i després per l'altre.
        Abans d'afegir un moviment a la llista moves comprova que el moviment és vàlid."""

        for i in range(-1, 24):
            if i == -1 or self.cell(i) > 0:
                if i+dice.die1 > 23 or self.cell(i+dice.die1) < 1: # Per no repetir moviments
                    move1 = Move([Jump(i, dice.die1), Jump(i+dice.die1, dice.die2)])  #Moure dues vegades la mateixa fitxa
                    self._add_if_valid(move1, moves)
                if i+dice.die2 > 23 or self.cell(i+dice.die2) < 1:
                    move2 = Move([Jump(i, dice.die2), Jump(i+dice.die2, dice.die1)])  #Moure dues vegades la mateixa fitxa però amb un ordre diferent de daus
                    self._add_if_valid(move2, moves)
                for j in range(-1, 24):
                    if j == -1 or self.cell(j) > 0: 
                        move1 = Move([Jump(i, dice.die1), Jump(j, dice.die2)])
                        move2 = Move([Jump(i, dice.die2), Jump(j, dice.die1)])
                        self._add_if_valid(move1, moves)
                        self._add_if_valid(move2, moves)

        if not moves: # Si no hi ha cap moviment possible utilitzant els dos daus probar amb el més gran
            dice_max = max(dice.die1, dice.die2)
            for i in range(-1, 24):
                move = Move([Jump(i, dice_max)])
                self._add_if_valid(move, moves)
            
        if not moves: # Prova amb només un, però ara amb el més petit
            dice_min = min(dice.die1, dice.die2)
            for i in range(-1, 24):
                move = Move([Jump(i, dice_min)])
                self._add_if_valid(move, moves)

        return moves
    
    def _valid_moves_double(self) -> list[Move]:
        """Retorna tots els moviments vàlids si el dau és doble."""
        moves_double: list[Move] = []
        moves = self._valid_moves_not_double()
        
        for j, move in enumerate(moves):
            if j == 0 or move != moves[j-1]:
                intermediate_board = self.play(move)
            
                if intermediate_board.over():
                    return moves
                
                moves2 = intermediate_board._valid_moves_not_double()
                for i, move2 in enumerate(moves2):
                    if i == 0 or move2 != moves2[i-1]:
                        moves_double.append(Move(move.jumps+move2.jumps))

        return moves_double
