import React from 'react';
import {Composition, useCurrentFrame} from 'remotion';
import {FamilyNightScene, SCENE_W, SCENE_H, FPS} from './FamilyNightScene';

const SceneComp: React.FC = () => {
  const frame = useCurrentFrame();
  return <FamilyNightScene frame={frame} />;
};

export const Root: React.FC = () => (
  <Composition id="Scene" component={SceneComp} durationInFrames={150} fps={FPS} width={SCENE_W} height={SCENE_H} />
);
