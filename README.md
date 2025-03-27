# Backgammon projecte AP2
## Presentació/descripció 
Aquest projecte consisteix en el desenvolupament del nucli d'un servidor de **Backgammon**.

El sistema gestiona la lògica del joc, incloent-hi la validació de moviments, torns dels jugadors... És a dir, assegura que es compleixen les normes del joc. Permet jugar partides entre dos humans, un humà contra un bot i partides de bot contra bot. A més, s'ha creat un mòdul específic per poder gestionar usuaris i partides.

Finalment, s'han desenvolupat proves unitàries per asegurar el funcionament correcte de les funcions principals.

## Estructura

El projecte consta de quatre grans parts:

+ `board.py`: mòdul en el qual s'implementa la classe Board, que aplica tota la lògica del joc.
- `human_vs_human`: programa que permet jugar una partida entre dues persones des de la terminal de l'ordinador.
* `bot.py`: implementació d'un bot, donat un tauler retorna el millor moviment. Aquest bot permet jugar partides d'humpa contra bot i bot contra bot.
+ `arena.py`: permet emmagatzemar usuaris i disputar partides entre aquests.

En aquest document estan explicats amb més detall els diferents aspectes que s'han tingut en compte en aquestes diferents parts. Principalment, s'esmenten les decisions de disseny què s'han pres i s'explica detalladament l'estructura de parts del programa per si es necessita en algun moment aquesta informació. 

Abans d'això hi ha un petit apartat per aprendre com s'han d'escriure els moviments per jugar.


## Com jugar?
Abans d'intentar jugar cal tenir clares les regles del joc, en aquest link les podeu trobar ben explicades:  https://www.bkgm.com/rules.html

Per tal de poder jugar s'ha dexecutar el programa `human_vs_human` (si es vol jugar persona contra persona) o el programa `human_vs_bot` (si es vol jugar contra la màquina) a la terminal. Els moviments es llegeixen a través de la funció `read_move()`. Els moviments que es volen fer en una tirada s'han de posar tots **a la mateixa línia**. Has de posar de quin punt a quin punt vols anar. Escribint cada moviment el seu inici i el seu final. Els números que s'han de posar són els que apareixen al tauler (de l'1 al 24). Per treure fitxes de la barra es considera que és la posició -1.

> [!WARNING]
> Si vols treure fitxes fora i es passen del 24, NO s'ha de posar sempre 25. S'ha de posar el que sumarien els daus **exactament**.

Pel que fa a aquest últim avis... Si per exemple tenim una fitxa a la posició 22 i com a dau tenim un 5, per treure-la fora hauríem de posar: 22 27. (22 + 5 = 27)
Finalment, si no hi ha moviments vàlids cal prèmer ENTER.

Les fitxes vermelles corresponen al jugador blanc i les fitxes verdes al jugador verd. El blanc va d'esquerra a dreta i el negre a l'inrevés. Veureu que quan és el torn del jugador negre els números de les caselles van cap a l'altre sentit, és per facilitar a aquest jugador les seves tirades.


**Exemple per escriure moviments**
![terminal](images/Moviments1.png 'terminal')

És el torn del blanc. Suposem que volem moure de la 12 a la 19 utilitzant els dos daus en la mateixa fitxa.

        >>> 12 14  14 19 # primer utilitzem el dau 2 i després el cinc, fent una parada a la casella 14
        >>> 12 19        # Això seria incorrecte

Volem moure de la 17 a la 22 i de la 1 a la 3.

        >>> 17 22  1 3
        >>> 1 3  17 22       # En aquest cas les dues entrades són correctes


**Exemple treure de la barra i daus dobles**
![terminal](images/ex_bar.png 'terminal')

Torn del negre. Fixeu-vos com les caselles van en sentit contrari. Hem de treure una fitxa de la barra i a més tenim daus dobles. La tirada ha de començar amb -1 obligatòriament. Alguns moviments **vàlids** serien:

        >>> -1 5  5 10  10 15  17 22
        >>> -1 5  13 18  12 17  12 17


Alguns moviments **incorrectes**:

        >>> 8 13  8 13  13 18  13 18       # No hem tret la de la barra
        >>> 8 13  -1 5  13 18  13 18       # La de la barra ha de ser la primera en sortir
        >>> -1 5                           # Moviment massa curt, s'han d'utilitzar tots els daus possibles    

**Exemple treure fitxes fora**
![terminal](images/bear_off.png 'terminal')

És el torn del negre. Suposem que volem moure de la 22 a fora i la 22 una altra vegada fora.

        >>> 22 25  22 28    # Correcte
        >>> 22 25  22 25    # Incorrecte -> s'han de sumar exactament els daus



## Board
### Valid_moves
La funció `valid_moves()` es recolza en quatre funcions auxiliars per tal de poder donar tots els moviments vàlids del tauler. En primer lloc, `valid_moves_not_double` prepara les possibles combinacions de salts amb uns daus donats. Prova a moure dues vegades la mateixa fitxa, i després prova a moure una segona diferent. Abans d'afegir el moviment es crida a `add_if_valid`. Si una vegada es proven totes les combinacions la llista segueix buida, aleshores es proven els moviments amb només un dau (el més gran), i si continua buida, aleshores es prova amb el més petit.

+ **_valid_moves_not_double:** genera les combinacions inicials
- **_add_if_valid:** s'encarrega d'agefir el moviment si és vàlid, això ho fa cridant `validate`
* **_validate:** comprova que el moviment és vàlid amb la certesa que aquest moviment ha estat generat per `valid_moves_not_double`. Per tant, hi ha coses que no comprova, com per exemple que s'utilitzin els daus que han tocat a la tirada. Com coneixem els moviments que arriben a `validate`, tenim la garantia que algunes coses no passaran.
- **_valid_moves_double:** prova a fer els primers dos moviments, generant-los amb `valid_moves_not_double`. Per cada moviment, el juga en un tauler intermig i torna a general els moviments vàlids "simples" d'aquest nou tauler. Per acabar, junta els primers dos moviments amb els dos últims (totes les combinacions) intentant evitar repeticions.

> [!IMPORTANT]
> Totes quatre són funcions privades perquè individualment NO retornarien els moviments vàlids per tots els cassos. Com ja he dit, són funcions auxiliars.

Finalment, `valid_moves` simplement el que fa és distingir si s'ha de fer un moviment amb daus dobles o no.

### Altres funcions
Per poder implementar la lògica del joc, he hagut de crear altres funcions privades específiques: `_can_bear_of`, `_occupied` i `_opponent`. Totes tres són funcions prou senzilles, és a dir, amb veure l'especificació de cadascuna ja és prou per saber què fan.

## El bot
Per fer el bot he implementat la funció `score`, que donat un tauler et retorna la seva puntuació, tal com s'indicava a la pràctica. El bot escull el moviment que dona lloc al tauler de millor puntuació.
Per puntuar un tauler he tingut en compte les següents coses: 

- Fitxes que es queden soles, especialment si es troben en posicions avançades del tauler
- Matar fitxes de l'adversari
- Treure fitxes fora (bear off)

Implícitament, també es té en compte avançar les fitxes més llunyanes. Això es deu a que, si dos taulers tenen la mateixa puntuació, el "bot" escollirà sempre el que ha aparegut primer al llistat de moviments vàlids. Com `valid_moves` genera els moviments en ordre de caselles creixent, els primers moviments que apareixen són els de les fitxes que estan al principi.

Pel que fa als aspectes que he comentat abans, he puntuat positivament treure fitxes fora i matar l'adversari, però aquesta última acció no suma tant. He decidit fer-ho així perquè sinó es feia massa pesat si el bot matava tota l'estona. A més, no sempre surt a compte matar. Deixar fitxes soles (bloats) penalitza. Aquesta penalització es fa per trams; com més avançada està la fitxa pitjor. 

## Arena
Aquest últim mòdul és el que la pàctica deixava més lliure. He decidit implementar les classes `User` i `Game` mitjançant dataclasses:

        ```
        @dataclass
        class User:
            id: int
            username: str
            wins: int
            num_games: int
            games: list['Game']
        ```
Cada usuari té un identificador i un username.

## Tests