import { Matrix, Point } from '../../aocutils';

export function sortByPosition(p1: Point, p2: Point) {
  return p1[0] !== p2[0] ? p1[0] - p2[0] : p1[1] - p2[1];
}

export class Character {
  power: number;
  hp: number;

  constructor(power = 3, hp = 200) {
    this.power = power;
    this.hp = hp;
  }
}

export class Cavern extends Matrix<string> {
  static Elf = 'E';
  static Goblin = 'G';
  static Wall = '#';
  static Space = '.';

  private characters: Map<Point, Character> = new Map();

  constructor(data: string[][]) {
    super(data);
    this.characters = [...this.findAll(Cavern.Elf), ...this.findAll(Cavern.Goblin)].reduce(
      (acc, position) => {
        acc.set(position, new Character());
        return acc;
      },
      new Map(),
    );
  }

  public move(from: Point, to: Point) {
    // first-update characters in the map
    const character = this.characters.get(from)!;
    this.characters.delete(from);
    this.characters.set(to, character);

    // then the cavern itself
    this.set(to, this.get(from));
    this.set(from, Cavern.Space);
  }

  public getCharacterPositionsInOrder() {
    return [...this.characters.keys()].sort((p1, p2) => sortByPosition(p1, p2));
  }

  public removeDeadCharacter(position: Point) {
    this.characters.delete(position);
    this.set(position, Cavern.Space);
  }

  public adjecentEnemyPositions(characterPosition: Point) {
    return this.neighborPositions(characterPosition, false).filter((position) =>
      this.isEnemy(characterPosition, position),
    );
  }

  public enemyPositions(characterPosition: Point) {
    return [...this.characters.keys()].filter(
      (position) => position !== characterPosition && this.isEnemy(characterPosition, position),
    );
  }

  public getCharacter(position: Point) {
    return this.characters.get(position)!;
  }

  public neighborValidPositions(position: Point) {
    return this.neighborPositions(position, false).filter(
      (position) => this.get(position) !== Cavern.Wall,
    );
  }

  public neighborSpacePosition(position: Point) {
    return this.neighborPositions(position, false).filter(
      (position) => this.get(position) === Cavern.Space,
    );
  }

  private isEnemy(characterPosition: Point, otherPosition: Point) {
    const currentCharacterType = this.get(characterPosition);
    const otherCharacterType = this.get(otherPosition);
    return (
      otherCharacterType !== currentCharacterType &&
      [Cavern.Elf, Cavern.Goblin].includes(otherCharacterType)
    );
  }
}
