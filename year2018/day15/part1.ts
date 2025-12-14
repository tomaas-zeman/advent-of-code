import { Config } from '../..';
import { HashSet, manhattan, Point } from '../../aocutils';
import { Cavern, Character, sortByPosition } from './common';

function findPossibleTargets(cavern: Cavern, position: Point): Point[] {
  const targets = new HashSet<Point>();
  for (let enemyPosition of cavern.enemyPositions(position)) {
    for (let enemyNeighborPosition of cavern.neighborSpacePosition(enemyPosition)) {
      targets.add(enemyNeighborPosition);
    }
  }
  return [...targets.values()];
}

function move(cavern: Cavern, characterPosition: Point, possibleTargets: Point[]) {
  const foundTargets = new HashSet<Point>();

  const visited = new HashSet();
  const queue = [characterPosition];

  while (queue.length > 0) {
    const position = queue.pop()!;

    if (visited.has(position)) {
      continue;
    }
    visited.add(position);

    let targetsReached = false;

    for (const nextPosition of cavern.neighborSpacePosition(position)) {
      if (possibleTargets.includes(nextPosition)) {
        foundTargets.add(nextPosition);
        targetsReached = true;
      } else {
        queue.unshift(nextPosition);
      }
    }

    if (targetsReached) {
      break;
    }
  }

  if (!foundTargets.size) {
    return;
  }

  const targetToFollow = [...foundTargets.values()].sort((p1, p2) => sortByPosition(p1, p2))[0];

  let shortestDistance = manhattan(targetToFollow, characterPosition);
  let newPosition = characterPosition;

  for (let neighborPosition of cavern.neighborSpacePosition(characterPosition)) {
    const newDistance = manhattan(targetToFollow, neighborPosition);
    if (newDistance < shortestDistance) {
      newPosition = neighborPosition;
    }
  }

  cavern.move(characterPosition, newPosition);
}

function attack(cavern: Cavern, attackerPosition: Point, adjescentEnemies: Point[]) {
  const [victim, victimPosition] = adjescentEnemies
    .map((position) => [cavern.getCharacter(position), position] as [Character, Point])
    .sort(([c1, p1], [c2, p2]) => (c1.hp !== c2.hp ? c1.hp - c2.hp : sortByPosition(p1, p2)))[0];

  victim.hp -= cavern.getCharacter(attackerPosition).power;

  if (victim.hp <= 0) {
    cavern.removeDeadCharacter(victimPosition);
  }
}

export async function run(data: string[], config: Config): Promise<string | number> {
  const cavern = new Cavern(data.map((line) => line.split('')));

  let result = 0;

  while (true) {
    let enemyExists = true;

    for (let position of cavern.getCharacterPositionsInOrder()) {
      if (!cavern.enemyPositions(position).length) {
        enemyExists = false;
        break;
      }

      let adjescentEnemies = cavern.adjecentEnemyPositions(position);
      if (adjescentEnemies.length) {
        attack(cavern, position, adjescentEnemies);
        continue;
      }

      const possibleTargets = findPossibleTargets(cavern, position);
      if (possibleTargets.length) {
        move(cavern, position, possibleTargets);

        adjescentEnemies = cavern.adjecentEnemyPositions(position);
        if (adjescentEnemies.length > 0) {
          attack(cavern, position, adjescentEnemies);
        }
      }
    }

    if (!enemyExists) {
      break;
    }
  }

  return result;
}

export const testResult = 18740;
